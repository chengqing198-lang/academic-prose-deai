# Academic Prose De-AI (`v2.3.0`)

<p align="center">
  <img src="assets/social_preview.png" alt="Academic Prose De-AI v2.3.0" width="100%">
</p>

**`HoloCadence-1D v2.2.0`-Aligned Bilingual (`EN` / `ZH` / `ZH-EN`) Academic Prose Repair, `DualScaleWMBE v1` Working-Memory Bridging & `Gate-0` Fact-Conservation Toolkit**  
**对齐 `HoloCadence-1D v2.2.0` 十五通道积分梯度的中英双语学术论文去 AI 味、工作记忆搭桥与 `Gate-0` 事实零漂移校验技能库**

[![License: MIT](https://img.shields.io/badge/License-MIT-005C47.svg)](LICENSE)
[![Version](https://img.shields.io/badge/Version-v2.3.0-FD550A.svg)](SKILL.md)
[![Bilingual](https://img.shields.io/badge/Languages-English%20%7C%20Chinese%20%7C%20Bilingual-1E293B.svg)](references/holocadence_1d_alignment_and_bilingual_guide.md)

---

## Why Naive "AI Humanizers" Fail on Scientific Papers

Conventional "de-AI" prompts either swap synonyms (`utilize -> use`) while leaving **1D syntactic cadence homogenization (`20–32`-word medium-sentence plateaus)** untouched, or chop prose into robotic `10–14`-word staccato fragments—**increasing** structural AI risk under content-lexicon-blind detectors while silently corrupting numbers, signs, units, and citations!

`academic-prose-deai v2.3.0` pairs directly with **[`paper-ai-detector v2.2.0` (`HoloCadence-1D`)](https://github.com/chengqing198-lang/paper-ai-detector)** and **[`research-guardrails` (`Gate-0`)](https://github.com/chengqing198-lang/research-guardrails)** to enforce surgical, fact-conserving scientific prose repair across English, Chinese, and bilingual manuscripts (`.md`, `.tex`, `.docx`, `.pdf`).

---

## Six Core Capabilities

1. **15-Channel Integrated Gradients (`IG`) Surgical Repair Matrix**: Maps `HoloCadence-1D` top-5 structural channels (`sent_words`, `clause_ load`, `func_density`, `opener_pos`, `discourse_conn`, `voice_passive`, etc.) directly to targeted syntactic edits in English and Chinese (`|Σ|_ZH = 48`).
2. **3-Tier Asymmetric Dispersion & `IMRaD V-Trough` Modulation**: Breaks `>= 3` consecutive `20–32`-word (`47–75` CJK char) sentences via genuine **Anchor (`<= 16w`) + Elaboration (`17–27w`) + Extended Derivation (`34–48w`)** asymmetry while preserving compact factual Methods troughs.
3. **`DualScaleWMBE v1` Cognitive Cadence & Eye-Tracking Bridging**: Evaluates micro sentence-to-sentence entity overlap, flags bare demonstrative ambiguity (`This / These / 这表明 / 该现象` after multi-noun sentences), and verifies **Paragraph-Final Entity `DAG` Sink Closure (`>= 0.85`, `0` hollow summary tails)**.
4. **Zero Internal Scaffolding & Zero HARKing Linter**: Catches leaked development/pipeline labels (`Stage-8`, `Exp-10C`, `Universal-Input`, `阶段11`, `通用基线`) and post-hoc empirical numbers leaked into `Hypothesis` blocks (`把结论写成假说`).
5. **Bilingual `Gate-0` Numerical, Sign, Unit & Citation Conservation**: Verifies `100%` conservation of exact decimals, negative signs (`-0.99` vs `0.99`), inequalities (`p <= 0.0007`), units (`km`, `公里`, `百分点`, `Mg ha⁻¹`), and citations across `.md`, `.tex`, and `.docx`.
6. **Single-Pass Localized Anti-Over-Polishing Discipline**: Edits **only** paragraphs flagged by `paragraph_adaptive` (`6/2` mirror-reflected) & Multi-Peak `Haar + Posterior-Gradient` switch boundaries—never overwriting `HUMAN_CONSISTENT` prose.

---

## Quick Start

### 1. Install as an Agent Skill
```bash
git clone https://github.com/chengqing198-lang/academic-prose-deai.git ~/.agents/skills/academic-prose-deai
```

### 2. Run the Standalone Bilingual Linter & `Gate-0` Conservation Verifier
```bash
# Run the full adversarial & bilingual test suite
python -B scripts/test_academic_prose_deai_v2.py

# Audit an English, Chinese, or Bilingual manuscript (.md / .tex / .docx / .pdf)
python -B scripts/audit_scaffolding_and_cadence.py --strict-wmbe path/to/manuscript.docx

# Verify 100% Gate-0 numerical/sign/unit/citation conservation + WMBE non-degradation
python -B scripts/wmbe_and_gate0_cli.py verify-revision   --source path/to/draft_before.md   --revised path/to/draft_after.md   --output revision_verification.json
```

*(Optional)* Set `PAPER_AI_DETECTOR_ROOT` or install [`paper-ai-detector`](https://github.com/chengqing198-lang/paper-ai-detector) and pass `--holocadence --discipline EcoEnv --lexical-addon` for in-process `HoloCadence-1D v2.2.0` `2×2` Structure × Lexicon triage.

---

## Citation & License

Released under the [MIT License](LICENSE). See [`CITATION.cff`](CITATION.cff) (`ORCID: 0009-0005-4884-3861`).
