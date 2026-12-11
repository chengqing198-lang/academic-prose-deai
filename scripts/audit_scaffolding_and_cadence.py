#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Audit LaTeX/Markdown/DOCX/PDF manuscripts (English, Chinese, and Bilingual) for:
1. Banned English & Mandarin RLHF lexical clichés;
2. Leaked internal development / revision / agent scaffolding in headings, hypotheses, figure titles, and prose;
3. Result-to-hypothesis hindsight leakage ("把结论写成假说" / HARKing tells) in English and Chinese Hypothesis blocks;
4. DualScaleWMBE v1 cognitive cadence, inter-sentence bridging, bare-pronoun ambiguity, and paragraph-final entity DAG closure;
5. Optional in-process HoloCadence-1D v2.2.0 (`--holocadence`) structural AI-risk, `paragraph_adaptive` localization,
   Multi-Peak Haar + Posterior-Gradient switch boundaries, 15-channel IG drivers, and 2x2 lexical quadrant audit.
"""
from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

_HOLO_ENV = os.environ.get("PAPER_AI_DETECTOR_ROOT", "").strip()
HOLOCADENCE_RUNTIME = Path(_HOLO_ENV) if _HOLO_ENV else None

BANNED_CLICHE_STEMS = [
    r"delv\w*", r"leverag\w*", r"utiliz\w*", r"underscor\w*", r"multifaceted",
    r"pivotal", r"foster\w*", r"harness\w*", r"intricate", r"nuanced",
    r"showcas\w*", r"noteworthy", r"paramount", r"catalyz\w*",
]

ZH_BANNED_CLICHES = [
    r"深入探讨", r"深入剖析", r"深入挖掘", r"深入阐释",
    r"至关重要", r"不可或缺", r"多维度", r"全方位",
    r"赋能", r"彰显", r"凸显", r"核心抓手", r"生态闭环",
    r"注入(?:了)?(?:新的|强劲)?活力",
    r"提供(?:了)?(?:重要|有力|宝贵|坚实)(?:的)?(?:支撑|保障|启示)",
    r"奠定(?:了)?坚实(?:的)?基础",
]

SCAFFOLDING_PATTERNS = [
    r"universal[\s\-]+input\w*",
    r"universal[\s\-]+(?:green|blue|baseline|sensing|cross[\s\-]*sector|narrow|3d|tier|physical|shadow|waterway|\\ge|≥)",
    r"univ\.?\s*blue",
    r"pure[\s\-]+(?:regional|inter[\s\-]*city)",
    r"\boffload\w*\b",
    r"\bstage[\s\-]*(?:[3-9]|\d{2,})\b",
    r"\bpath\s+[ab12]\b",
    r"\bspec\s*\d+\b",
    r"\bv\d+\s*\+\s*\d+",
    r"hedonicbench\s+v\d",
    r"\bexp[\s\-_]*\d+[a-z]?\b",
    r"\btrack[\s\-_]*\d+[a-z]?\b",
    r"\bproshield\b|\bprose[\s\-_]*shield\b",
    r"\bantigravity\b",
    r"阶段\s*(?:[3-9]|\d{2,})",
    r"通用(?:输入|基线|绿蓝)",
    r"纯(?:区域|跨城)\s*H\d",
]

HYPOTHESIS_HINDSIGHT_PATTERNS = [
    (r"\b(?:double[sd]?|doubling|triple[sd]?|tripling|quadruple[sd]?|two[\s\-]*fold|three[\s\-]*fold|four[\s\-]*fold|halve[sd]?|most\s+potential|majority\s+of)\b", "empirical_multiple_or_share_spoiler"),
    (r"(?:翻(?:两|三|四)倍|[二三四]倍于|大多数潜在)", "zh_empirical_multiple_or_share_spoiler"),
    (r"\d+(?:\.\d+)?\s*\\?%", "empirical_percentage_in_hypothesis"),
    (r"\d+\.\d+", "empirical_decimal_in_hypothesis"),
    (r"(?:\d+\s*(?:--|–|-)\s*\d+|\b\d+)\s*(?:\\text\{\s*-?\s*)?(?:m|km|cm|mm|cny|usd|eur|米|千米|公里)\b", "empirical_distance_or_unit_cutoff_in_hypothesis"),
    (r"\bQ_?\{?\d+\}?", "empirical_quantile_grid_in_hypothesis"),
]

INTRO_PRETHEORY_SPOILER_PATTERNS = [
    (r"\b(?:triple[sd]?|tripling|three[\s\-]*fold|quadruple[sd]?|four[\s\-]*fold)\b", "pre_theory_intro_empirical_multiple_spoiler"),
    (r"(?:翻(?:三|四)倍|[三四]倍于)", "zh_pre_theory_intro_empirical_multiple_spoiler"),
]


def extract_hypothesis_blocks(tx: str) -> list[str]:
    blocks = []
    for m in re.finditer(
        r"(\\textbf\{(?:Hypothesis|假说)\b.*?)(?=\n\s*\n|\\(?:sub)*section\b|\\textbf\{(?:Hypothesis|假说)\b|\Z)",
        tx,
        flags=re.S | re.I,
    ):
        blocks.append(m.group(1).strip())
    for m in re.finditer(
        r"((?:\*\*(?:Hypothesis|假说)\b|^#{2,4}\s*(?:Hypothesis|假说)\b).*?)(?=\n\s*\n|^#{1,4}\s|\*\*(?:Hypothesis|假说)\b|\Z)",
        tx,
        flags=re.S | re.M | re.I,
    ):
        blocks.append(m.group(1).strip())
    return blocks


def sanitize_hypothesis_identifiers(block: str) -> str:
    s = re.sub(r"(?:Hypothesis|假说)\s*\d+", "Hypothesis", block, flags=re.I)
    s = re.sub(r"\$?H_?\{?\d+\}?\$?", "H", s)
    s = re.sub(r"Eqs?\.?\s*~?\(?\\ref\{[^}]+\}\)?", "Eq", s)
    s = re.sub(r"\b[23]D\b", "XD", s)
    return s


def run_holocadence_scan(path: Path, discipline: str, window_mode: str, lexical_addon: bool) -> dict:
    if HOLOCADENCE_RUNTIME is not None and HOLOCADENCE_RUNTIME.is_dir():
        rt_str = str(HOLOCADENCE_RUNTIME)
        if rt_str not in sys.path:
            sys.path.insert(0, rt_str)
    try:
        from paper_ai_detector.engine import scan  # type: ignore[import-not-found]
        from paper_ai_detector.ingest import read_document  # type: ignore[import-not-found]
    except ImportError:
        return {
            "available": False,
            "reason": "paper-ai-detector not found; install paper-ai-detector or set PAPER_AI_DETECTOR_ROOT",
        }

    paper = read_document(str(path))
    res = scan(
        paper,
        discipline=discipline,
        window_mode=window_mode,
        engine_mode="v30",
        genre="auto",
        lexical_addon=lexical_addon,
    )
    doc = res["document_level"]
    seg = res["segment_localization"]
    flagged_paras = [
        {
            "paragraph_idx": p["paragraph_idx"],
            "section": p.get("section"),
            "sent_start": p.get("sent_start"),
            "sent_end": p.get("sent_end"),
            "para_ai_prob": p.get("para_ai_prob"),
            "risk_tier": p.get("risk_tier"),
        }
        for p in seg.get("paragraphs", [])
        if p.get("risk_tier") in ("HIGH_RISK_1PCT", "ELEVATED_RISK_5PCT")
    ]
    return {
        "available": True,
        "version": res.get("version"),
        "model": res.get("model"),
        "language": res.get("language"),
        "genre": res.get("genre"),
        "window_mode": window_mode,
        "n_sentences": res.get("n_sentences"),
        "routed_ai_prob": doc.get("routed_ai_prob"),
        "risk_tier": doc.get("risk_tier"),
        "threshold_1pct_fpr": doc.get("threshold_1pct_fpr"),
        "threshold_5pct_fpr": doc.get("threshold_5pct_fpr"),
        "hybrid_splice_alert": doc.get("hybrid_splice_alert"),
        "flagged_paragraph_count": len(flagged_paras),
        "flagged_paragraphs": flagged_paras[:12],
        "switch_points": seg.get("switch_points"),
        "integrated_gradients_top5": seg.get("integrated_gradients_top5"),
        "lexical_addon": doc.get("lexical_addon"),
    }


def audit_tex(
    path: Path,
    include_wmbe: bool = True,
    strict_wmbe: bool = False,
    holocadence: bool = False,
    discipline: str = "EcoEnv",
    window_mode: str = "paragraph_adaptive",
    lexical_addon: bool = False,
) -> dict:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import wmbe_and_gate0_cli as wmbe_mod  # noqa: E402

    suf = path.suffix.lower()
    is_pdf = suf == ".pdf"
    if is_pdf:
        import pymupdf
        doc = pymupdf.open(str(path))
        tx_raw = "\n".join(pg.get_text("text") for pg in doc)
        doc.close()
        tx_prose = tx_raw
    elif suf == ".docx":
        tx_raw = wmbe_mod.read_docx_text(path)
        tx_prose = tx_raw
    else:
        tx = path.read_text(encoding="utf-8", errors="replace")
        tx_nc = re.sub(r"(?m)^\s*%.*$", "", tx)
        tx_raw = tx_nc
        tx_prose = re.sub(r"\\texttt\{[^{}]*\}|`[^`]*`", " ", tx_nc)

    cliches = [p for p in BANNED_CLICHE_STEMS if re.search(rf"\b{p}\b", tx_prose, flags=re.I)]
    if wmbe_mod.has_cjk(tx_prose):
        cliches.extend([p for p in ZH_BANNED_CLICHES if re.search(p, tx_prose)])

    structural_spans = re.findall(
        r"\\(?:section|subsection|caption)\*?\{(?:[^{}]|\{[^{}]*\})*\}|\\textbf\{(?:Hypothesis|假说)[^}]*\}|^#{1,3}\s+.*$",
        tx_prose,
        flags=re.S | re.M,
    )
    scaffolding_hits = []
    for pat in SCAFFOLDING_PATTERNS:
        for m in re.finditer(pat, tx_prose, flags=re.I):
            scaffolding_hits.append({"pattern": pat, "match": m.group(0)})

    hypothesis_blocks = [] if is_pdf else extract_hypothesis_blocks(tx_raw)
    hypothesis_leaks = []
    for idx, blk in enumerate(hypothesis_blocks, 1):
        clean_blk = sanitize_hypothesis_identifiers(blk)
        for pat, kind in HYPOTHESIS_HINDSIGHT_PATTERNS:
            for m in re.finditer(pat, clean_blk, flags=re.I):
                hypothesis_leaks.append({
                    "hypothesis_index": idx,
                    "violation": kind,
                    "match": m.group(0),
                })

    if not is_pdf:
        intro_m = re.search(
            r"(?:\\section\{Introduction\}|^#{1,2}\s*(?:1\.?\s*)?(?:Introduction|引言|绪论))(.*?)(?=\\section\{(?:Theoretical|Theory|Conceptual|Model)\b|^#{1,2}\s*(?:2\.?\s*)?(?:Theory|Theoretical|理论|理论框架))",
            tx_prose,
            flags=re.S | re.I | re.M,
        )
        if intro_m:
            intro_txt = intro_m.group(1)
            for pat, kind in INTRO_PRETHEORY_SPOILER_PATTERNS:
                for m in re.finditer(pat, intro_txt, flags=re.I):
                    hypothesis_leaks.append({
                        "hypothesis_index": 0,
                        "violation": kind,
                        "match": m.group(0),
                    })

    ok = (not cliches) and (not scaffolding_hits) and (not hypothesis_leaks)
    out = {
        "file": str(path),
        "banned_cliche_hits": cliches,
        "structural_spans_checked": len(structural_spans),
        "scaffolding_leak_count": len(scaffolding_hits),
        "scaffolding_leaks": scaffolding_hits[:15],
        "hypotheses_checked": len(hypothesis_blocks),
        "hypothesis_hindsight_leak_count": len(hypothesis_leaks),
        "hypothesis_hindsight_leaks": hypothesis_leaks[:15],
    }

    if include_wmbe:
        clean_prose = tx_raw if is_pdf else wmbe_mod.extract_clean_prose(tx_raw, ".md" if suf == ".docx" else path.suffix)
        wmbe_profile = wmbe_mod.evaluate_prose_text(clean_prose)
        out["cognitive_wmbe_v1"] = {
            "wmbe_v1_clarity_score": wmbe_profile["wmbe_v1_clarity_score"],
            "short_simple_le16_ratio": wmbe_profile["short_simple_le16_ratio"],
            "elaboration_18_28_ratio": wmbe_profile.get("elaboration_18_28_ratio"),
            "extended_derivation_ge35_ratio": wmbe_profile.get("extended_derivation_ge35_ratio"),
            "monotone_20_32_3run_count": wmbe_profile.get("monotone_20_32_3run_count"),
            "mean_sentence_words": wmbe_profile["mean_sentence_words"],
            "sent_len_iqr": wmbe_profile["sent_len_iqr"],
            "micro_staccato_burst": wmbe_profile["micro_staccato_burst"],
            "micro_rhythm_alternation": wmbe_profile["micro_rhythm_alternation"],
            "unbridged_transition_rate": wmbe_profile["unbridged_transition_rate"],
            "anaphoric_ambiguity_rate": wmbe_profile["anaphoric_ambiguity_rate"],
            "dag_sink_grounding": wmbe_profile["dag_sink_grounding"],
            "terminal_entity_grounding_rate": wmbe_profile["terminal_entity_grounding_rate"],
            "hollow_ending_paragraph_count": wmbe_profile["hollow_ending_paragraph_count"],
            "hollow_ending_paragraphs": wmbe_profile["hollow_ending_paragraphs"][:5],
            "bare_pronoun_ambiguity_examples": wmbe_profile["bare_pronoun_ambiguity_examples"][:5],
        }
        if strict_wmbe and wmbe_profile["sentences"] >= 8:
            wmbe_ok = (
                wmbe_profile["sent_len_iqr"] >= 4.0
                and wmbe_profile["micro_staccato_burst"] <= 0.35
                and wmbe_profile["terminal_entity_grounding_rate"] >= 0.75
                and wmbe_profile["hollow_ending_paragraph_count"] == 0
            )
            out["strict_wmbe_pass"] = wmbe_ok
            ok = ok and wmbe_ok

    if holocadence:
        hc = run_holocadence_scan(path, discipline=discipline, window_mode=window_mode, lexical_addon=lexical_addon)
        out["holocadence_1d_v2_2"] = hc
        if hc.get("available") and hc.get("risk_tier") == "HIGH_RISK_1PCT":
            ok = False

    out["verdict"] = "PASS" if ok else "FAIL"
    return out


def _parse_cli(argv: list[str]):
    strict = False
    holocadence = False
    lexical_addon = False
    discipline = "EcoEnv"
    window_mode = "paragraph_adaptive"
    files: list[str] = []
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--strict-wmbe":
            strict = True
        elif a == "--holocadence":
            holocadence = True
        elif a == "--lexical-addon":
            lexical_addon = True
        elif a == "--discipline" and i + 1 < len(argv):
            discipline = argv[i + 1]
            i += 1
        elif a == "--window-mode" and i + 1 < len(argv):
            window_mode = argv[i + 1]
            i += 1
        else:
            files.append(a)
        i += 1
    return strict, holocadence, lexical_addon, discipline, window_mode, files


if __name__ == "__main__":
    strict, holo, lex, disc, wmode, file_args = _parse_cli(sys.argv[1:])
    results = [
        audit_tex(
            Path(arg),
            include_wmbe=True,
            strict_wmbe=strict,
            holocadence=holo,
            discipline=disc,
            window_mode=wmode,
            lexical_addon=lex,
        )
        for arg in file_args
    ]
    print(json.dumps(results, indent=2, ensure_ascii=False))
    sys.exit(0 if all(r["verdict"] == "PASS" for r in results) else 1)
