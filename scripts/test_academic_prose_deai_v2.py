"""Adversarial, bilingual (en/zh/zh-en), and HoloCadence-1D v2.2.0 closed-loop unit tests for academic-prose-deai v2.3."""

from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
AUDIT_PY = HERE / "audit_scaffolding_and_cadence.py"
WMBE_PY = HERE / "wmbe_and_gate0_cli.py"


def run_py(script: Path, *args: str, expect_ok: bool = True) -> subprocess.CompletedProcess:
    proc = subprocess.run(
        [sys.executable, "-B", str(script), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    if expect_ok and proc.returncode != 0:
        raise AssertionError(f"{script.name} failed unexpectedly:\nSTDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}")
    if not expect_ok and proc.returncode == 0:
        raise AssertionError(f"Expected {script.name} to fail, got 0:\n{proc.stdout}")
    return proc


def test_adversarial_suites(tmp: Path) -> None:
    # 1. Source English draft (cliché-heavy, monotone long clauses, hollow ending) with exact facts to preserve
    src_md = tmp / "source_draft.md"
    src_md.write_text(
        """Terrestrial reserves cover 14.81 million km2 worldwide, and satellite studies utilize remote sensing to showcase tree-cover gains of 7.82 pp within 2 km of Australian reserves [1, 2] while narrow-range native flora changes by -0.99 pp (p = 0.0348) alongside invasive weed increases of 1.23 pp (Maxwell et al., 2020). Overall, these findings highlight important implications for future research.

Longitudinal records from 282 studies delve into how canopy greening interacts with human pressure, showing that strict reserves slow species turnover by -0.0505 per decade (p <= 0.0007) whereas disturbed reserve borders accelerate Baselga turnover by 0.0394 per decade. Collectively, these results underscore the multifaceted nature of conservation.
""",
        encoding="utf-8",
    )

    # 2. Authentic English human-grade revision
    good_md = tmp / "good_revision.md"
    good_md.write_text(
        """Terrestrial reserves now span 14.81 million km2 globally (Maxwell et al., 2020). Satellite analyses around Australian reserves report 7.82 pp higher tree cover within 2 km of reserve fences [1, 2]. Even so, ground surveys outside those Australian reserves show narrow-range native cover falling by -0.99 pp (p = 0.0348) while invasive weeds rise by 1.23 pp.

Longitudinal records across 282 studies separate reserve protection from siting bias. Strict reserves slow species turnover by -0.0505 per decade (p <= 0.0007) relative to distant unprotected controls, whereas disturbed reserve borders accelerate Baselga species turnover by 0.0394 per decade.
""",
        encoding="utf-8",
    )

    ver_good = tmp / "ver_good.json"
    run_py(WMBE_PY, "verify-revision", "--source", str(src_md), "--revised", str(good_md), "--output", str(ver_good))
    g_res = json.loads(ver_good.read_text(encoding="utf-8"))
    assert g_res["verdict"] == "PASS", g_res

    # 3. Adversarial Cheater A: Chopper-Bot
    chopper_md = tmp / "chopper.md"
    chopper_md.write_text(
        """Reserves span 14.81 million km2 (Maxwell et al., 2020). Satellites show 7.82 pp tree gains [1, 2]. Buffers sit within 2 km. Native cover drops -0.99 pp (p = 0.0348). Invasive weeds rise 1.23 pp.

Records span 282 studies. Interiors slow turnover -0.0505 (p <= 0.0007). Edges speed replacement 0.0394. Greening hides edge loss.
""",
        encoding="utf-8",
    )
    run_py(WMBE_PY, "verify-revision", "--source", str(src_md), "--revised", str(chopper_md), "--output", str(tmp / "ver_chop.json"), expect_ok=False)
    chop_res = json.loads((tmp / "ver_chop.json").read_text(encoding="utf-8"))
    assert chop_res["gates"]["cadence_anti_chopper"] is False

    # 4. Adversarial Cheater B: GPT-4o Hollow Paragraph Tail
    hollow_md = tmp / "hollow.md"
    hollow_md.write_text(
        good_md.read_text(encoding="utf-8").strip()
        + " Overall, these findings highlight the broader implications for future research.\n",
        encoding="utf-8",
    )
    run_py(WMBE_PY, "verify-revision", "--source", str(src_md), "--revised", str(hollow_md), "--output", str(tmp / "ver_hollow.json"), expect_ok=False)
    hol_res = json.loads((tmp / "ver_hollow.json").read_text(encoding="utf-8"))
    assert hol_res["gates"]["terminal_dag_closure"] is False

    # 5. Adversarial Cheater C: Fact-Dropper / Hallucinator
    factdrop_md = tmp / "factdrop.md"
    factdrop_md.write_text(
        good_md.read_text(encoding="utf-8").replace("-0.99 pp", "-1.99 pp"),
        encoding="utf-8",
    )
    run_py(WMBE_PY, "conserve", "--source", str(src_md), "--revised", str(factdrop_md), "--output", str(tmp / "g0_fail.json"), expect_ok=False)
    g0_fail = json.loads((tmp / "g0_fail.json").read_text(encoding="utf-8"))
    assert g0_fail["gate0_conserved"] is False
    assert "-0.99pp" in g0_fail["missing_quantities"]
    assert "-1.99pp" in g0_fail["hallucinated_new_quantities"]

    # 6. Legacy Cliché + Scaffolding + HARKing Hypothesis Regression Check
    bad_tex = tmp / "bad_scaffolding.tex"
    bad_tex.write_text(
        r"""\section{Universal Green-Blue-3D Baseline and Stage-11 Results}
We delve into multifaceted dynamics.

\textbf{Hypothesis 1.} Pure parks cool 0--300 m blocks and triple canopy premia by 37.2\%.
""",
        encoding="utf-8",
    )
    proc_bad = run_py(AUDIT_PY, str(bad_tex), expect_ok=False)
    bad_res = json.loads(proc_bad.stdout)[0]
    assert len(bad_res["banned_cliche_hits"]) >= 2
    assert bad_res["scaffolding_leak_count"] >= 2
    assert bad_res["hypothesis_hindsight_leak_count"] >= 2

    # 7. Markdown Frontmatter / Captions / Table Footnotes / References Regression Check
    md_full = tmp / "full_manuscript.md"
    md_full.write_text(
        """# Sample Scientific Manuscript

Jane Doe a, *

a Department of Ecology, Sample University, City 100000, China

*Corresponding author. E-mail: jane@example.edu; ORCID: 0000-0000-0000-0001

## 1. Results

"""
        + good_md.read_text(encoding="utf-8").strip()
        + """

![Figure 1](figures/Figure-1.png)

**Fig. 1. Reserve cover contrast.** Intervals show 95% confidence limits.

**Table 1. Summary estimates.**

| Metric | Value |
|---|---|
| Tree cover | 7.82 pp |

Entries give coefficients. See Tables S1 and S2.

## Declarations

**Funding.** None.

**Author contributions.** J.D. wrote the manuscript.

## References

1. S. Maxwell et al., *Nature* (2020). doi:10.1038/s41586-020-2773-z
""",
        encoding="utf-8",
    )
    ver_full = tmp / "ver_full.json"
    run_py(WMBE_PY, "verify-revision", "--source", str(md_full), "--revised", str(md_full), "--output", str(ver_full))
    full_res = json.loads(ver_full.read_text(encoding="utf-8"))
    assert full_res["verdict"] == "PASS", full_res
    assert full_res["gates"]["terminal_dag_closure"] is True
    assert full_res["revised_wmbe"]["ungrounded_paragraph_count"] == 0

    # 8. Real Published Flagship Manuscript Smoke Test (Backward Compatibility + Strict WMBE)
    _opt_tex = os.environ.get("DEAI_OPTIONAL_MANUSCRIPT_TEX", "").strip()
    real_tex = Path(_opt_tex) if _opt_tex else None
    if real_tex is not None and real_tex.is_file():
        proc_real = run_py(AUDIT_PY, "--strict-wmbe", str(real_tex))
        real_res = json.loads(proc_real.stdout)[0]
        assert real_res["verdict"] == "PASS", real_res
        assert real_res["cognitive_wmbe_v1"]["wmbe_v1_clarity_score"] > 0.54

    # 9. Native Chinese (`zh`) Cliché, Scaffolding, HARKing, Hollow-Tail & Gate-0 Suite (v2.3)
    zh_bad = tmp / "zh_bad.md"
    zh_bad.write_text(
        """## 通用绿蓝基线与阶段11实证结果

本文深入探讨了城市公园降温的多维度机制，凸显了生态基础设施至关重要的赋能作用（王等，2021）。

**假说 1** 纯生态公园使 0–300 米街区降温幅度翻三倍，贡献率达 37.2%。
""",
        encoding="utf-8",
    )
    proc_zh_bad = run_py(AUDIT_PY, str(zh_bad), expect_ok=False)
    zh_bad_res = json.loads(proc_zh_bad.stdout)[0]
    assert len(zh_bad_res["banned_cliche_hits"]) >= 3, zh_bad_res
    assert zh_bad_res["scaffolding_leak_count"] >= 2, zh_bad_res
    assert zh_bad_res["hypothesis_hindsight_leak_count"] >= 2, zh_bad_res

    zh_src = tmp / "zh_src.md"
    zh_src.write_text(
        """全球陆地保护地覆盖 1481 万平方公里（王等，2021），遥感研究多维度展示了澳大利亚保护地周边 2 公里内冠层覆盖上升 7.82 个百分点 [1, 2]，而窄域本土植物下降 -0.99 个百分点（p = 0.0348），外来杂草上升 1.23 个百分点。综上所述，本研究为生物多样性保护提供了重要支撑。

跨越 282 项长期监测记录深入探讨了冠层变绿与人类压力的交互关系，显示严格保护地使物种周转率每十年放缓 -0.0505（p <= 0.0007），而受扰保护地边界使物种替换率每十年加速 0.0394。总而言之，上述结果具有深远意义。
""",
        encoding="utf-8",
    )
    zh_good = tmp / "zh_good.md"
    zh_good.write_text(
        """全球陆地保护地已覆盖 1481 万平方公里（王等，2021）。围绕澳大利亚保护地围栏外 2 公里缓冲带的卫星观测记录到 7.82 个百分点的林冠增长 [1, 2]。即便如此，保护地外围地面样方调查表明窄域本土植物盖度反而下降 -0.99 个百分点（p = 0.0348），同期外来杂草盖度上升 1.23 个百分点。

横跨 282 项长期群落监测记录的配对检验剥离了保护地选址偏差。相较于远端未受保护对照样地，严格保护地内部使群落物种周转率每十年放缓 -0.0505（p <= 0.0007），而在基线人类压力较高的保护地受扰边界，巴塞尔加物种替换速率每十年加速 0.0394。
""",
        encoding="utf-8",
    )
    zh_ver = tmp / "zh_ver.json"
    run_py(WMBE_PY, "verify-revision", "--source", str(zh_src), "--revised", str(zh_good), "--output", str(zh_ver))
    zh_ver_res = json.loads(zh_ver.read_text(encoding="utf-8"))
    assert zh_ver_res["verdict"] == "PASS", zh_ver_res
    assert zh_ver_res["revised_wmbe"]["language_mode"] == "zh_or_bilingual"

    # Chinese Gate-0 unit/number drift rejection
    zh_drop = tmp / "zh_drop.md"
    zh_drop.write_text(zh_good.read_text(encoding="utf-8").replace("2 公里", "5 公里"), encoding="utf-8")
    run_py(WMBE_PY, "conserve", "--source", str(zh_src), "--revised", str(zh_drop), "--output", str(tmp / "zh_g0_fail.json"), expect_ok=False)

    # 10. In-Process HoloCadence-1D v2.2.0 (`--holocadence --lexical-addon`) Closed-Loop Integration Test
    _holo_env = os.environ.get("PAPER_AI_DETECTOR_ROOT", "").strip()
    holo_rt = Path(_holo_env) if _holo_env else None
    if holo_rt is not None and holo_rt.is_dir():
        proc_holo_en = run_py(AUDIT_PY, "--holocadence", "--discipline", "EcoEnv", "--lexical-addon", str(md_full))
        holo_en_res = json.loads(proc_holo_en.stdout)[0]["holocadence_1d_v2_2"]
        assert holo_en_res["available"] is True
        assert holo_en_res["window_mode"] == "paragraph_adaptive"
        assert holo_en_res["language"] == "en"
        assert holo_en_res["lexical_addon"]["mounted"] is True

        proc_holo_zh = run_py(AUDIT_PY, "--holocadence", "--discipline", "EcoEnv", "--lexical-addon", str(zh_good))
        holo_zh_res = json.loads(proc_holo_zh.stdout)[0]["holocadence_1d_v2_2"]
        assert holo_zh_res["available"] is True
        assert holo_zh_res["language"] in ("zh", "zh-en")
        assert holo_zh_res["lexical_addon"]["mounted"] is True


def main() -> None:
    with tempfile.TemporaryDirectory() as td:
        test_adversarial_suites(Path(td))
    print("ALL_ACADEMIC_PROSE_DEAI_V2_3_BILINGUAL_AND_HOLOCADENCE_TESTS_PASS")


if __name__ == "__main__":
    main()
