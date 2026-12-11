---
name: academic-prose-deai
description: >-
  Eliminate "AI-generated" prose clichés ("AI味"), stealth 1D syntactic-cadence
  homogenization, internal development/revision scaffolding ("改稿脚手架外露"), naive
  short-sentence chopping traps, bare-pronoun ambiguity, and hollow paragraph endings
  in English, Chinese, and bilingual academic papers by aligning directly with
  HoloCadence-1D (paper-ai-detector v2.2.0): enforcing 1D domain-driven narrative flow,
  3-tier asymmetric Anchor–Elaboration–Derivation dispersion, IMRaD V-trough sectional
  modulation, 15-channel Integrated Gradients surgical repair, DualScaleWMBE v1
  working-memory bridging, bilingual paragraph-final entity DAG closure, and Gate-0
  fact/unit/citation conservation. Use whenever drafting, revising, or polishing
  English or Chinese manuscripts, dissertations, headings, hypotheses, tables,
  figure captions, or response letters across scientific journals (Nature, Science,
  PNAS, NEE, Nature Cities, Nature Water, Ecological Economics, JEEM, LUP, WRR,
  MEE, Global Change Biology, ACL/ICLR, and Chinese SCI/EI/CSSCI journals).
---

# Academic Prose De-AI, `HoloCadence-1D` Alignment & Verifiable Discourse Craft (`v2.3`)

## Core Mission
Senior editors, referees, human readers, and 1D syntactic-spectral detectors (`HoloCadence-1D`) identify AI-generated, buzzword-scrubbed ("de-AI'd"), or over-polished manuscripts across **English (`en`), Chinese (`zh`), and Bilingual (`zh-en`)** academic prose from **nine structural and lexical pathologies**:
1. **Lexical uniformity (`OVERT_UNSCRUBBED_AI_PATTERN`)**: repetitive English RLHF buzzwords (*delve, leverage, underscore, multifaceted, pivotal, foster, harness, intricate*) or Mandarin RLHF clichés (*深入探讨, 至关重要, 多维度, 赋能, 彰显, 核心抓手, 提供了重要支撑*).
2. **Stealth 1D medium-bloat homogenization (`STEALTH_LEXICON_SCRUBBED_AI_PATTERN`)**: scrubbing surface buzzwords while leaving preference-decoded **`20–32`-word (`46–75` CJK char) medium-sentence runs**, symmetric post-comma participial/resultative tails (`, thereby V-ing...` / `，从而进一步…`), stacked abstract nominalizations (`-tion/-ity` / `-化/-性` + `> 20`-char `的` chains), and flattened **`U/J` section curves** that erase the human **`IMRaD V-trough`**.
3. **The opposite `Chopper-Bot` fragment trap**: mechanically chopping complex prose into uniform `<= 12`-word (`<= 28` CJK char) staccato fragments (`micro_staccato_burst`), starving extended `>= 35–45`-word hypotactic derivations and increasing backward regressive eye movements (`+0.46 pp`).
4. **Hollow paragraph-final summary tails**: ending paragraphs with entity-free commentary (*"Overall, these findings highlight..."* / *"综上所述，本研究具有重要的理论与实践意义"*), polluting episodic working-memory slots (`recency_slot_pollution`) and breaking paragraph entity `DAG` closure.
5. **Unbridged transitions & bare-demonstrative ambiguity**: stripping connectors (`Moreover` / `此外`) without placing a shared domain entity in subject position, or opening with bare `This / These / It` (`这表明 / 这些结果说明`) after a multi-noun sentence.
6. **Internal development / prompt scaffolding leakage ("开发过程脚手架外露")**: echoing workflow flags (*"Universal Green–Blue–3D Baseline"*, *"Pure Regional H3"*, *"Stage-11"*, *"阶段11"*, or internal tool/model codenames) into headings, hypothesis names, figure labels, or AI disclosures.
7. **Result-to-hypothesis hindsight leakage ("把结论写成假说 / HARKing痕迹")**: projecting fitted multiples (*"triple"*, *"翻三倍"*), decimals (*"37.2 °C"*), or empirical bins (*"0–300 m"*, *"Q10–Q50 > Q90"*) backward into formal `Hypothesis` blocks or pre-theory `Introduction` setup.
8. **Silent fact / unit / citation drift during polishing**: dropping numbers, unbinding units (`159.2 mm`), flipping `p`-value inequality signs, or hallucinating novel numbers during language editing.
9. **Recursive multi-pass over-polishing & isolated-paragraph blind editing (`L3` attention starvation)**: running repeated AI "polish it again" passes on clean human-consistent sections erodes cross-paragraph entity diversity (`-4.70 pp` `L3` entity lookback).

This skill eliminates all nine pathologies via a **Closed-Loop Two-Tier Architecture**: `HoloCadence-1D v2.2.0` (`paragraph_adaptive` + Multi-Peak `Haar` switch boundaries + 15-channel Midpoint IG + `2×2` lexical quadrant) + `DualScaleWMBE v1` + `Gate-0` paired with full-manuscript domain-logic review.

---

## Step 1: Load Curated Lexicon, `HoloCadence-1D` Repair Matrix & Anti-Scaffolding References
Before drafting or revising any manuscript section, read:
- [holocadence_1d_alignment_and_bilingual_guide.md](./references/holocadence_1d_alignment_and_bilingual_guide.md) — **15-channel `HoloCadence-1D` IG → surgical repair matrix**, `IMRaD V-trough` sectional targets, `2×2` Structure × Lexicon protocol, and Chinese (`|Σ|_ZH = 48`) de-AI rules.
- [user_curated_academic_lexicon.md](./references/user_curated_academic_lexicon.md) — high-register formal English academic verbs and rhetorical pivots (`1–2` crisp items per paragraph; zero colloquialisms).
- [scaffolding_free_1d_narrative.md](./references/scaffolding_free_1d_narrative.md) — purging internal revision scaffolding and HARKing spoilers.
- [dualscale_wmbe_and_discourse_closure.md](./references/dualscale_wmbe_and_discourse_closure.md) — 3-tier asymmetric dispersion, working-memory bridging, and paragraph `DAG` closure rules.

---

## Step 2: Mandatory Bilingual "AI-Slop" & Formulaic Template Blacklist (Purge & Replace)

| Language | Banned LLM Cliché / Syntactic Tell | Authentic Journal-Native Replacement |
|---|---|---|
| **EN** | `delve into` / `dive deep into` / `unveil` | `unpack`, `parse out`, `tease out`, `ascertain`, `examine`, `isolate` |
| **EN** | `leverage` / `utilize` / `harness` | `exploit` (quasi-experiments), `draw on`, `use`, `employ` |
| **EN** | `underscore` / `highlight` / `showcase` / `bolster` | `bear out`, `attest to`, `lend weight to`, `substantiate`, `crystallize` |
| **EN** | `multifaceted` / `intricate` / `nuanced` / `tapestry` | `disparate`, `layered`, `idiosyncratic`, `non-trivial`, `salient` |
| **EN** | `pivotal` / `crucial` / `paramount` / `transformative` | `consequential`, `cardinal`, `foremost`, `central`, `decisive` |
| **EN** | `foster` / `facilitate` / `catalyze` / `spearhead` | `spur`, `precipitate` (adverse shocks), `afford`, `underpin`, `buttress` |
| **EN** | `Moreover / Furthermore / Additionally / Notably` | Shared-entity subject carry-over, OR `Not least,`, `Admittedly,`, `Even so,`, `Conversely,` |
| **EN** | Post-comma `, thereby V-ing...` / `Overall, these findings...` | Finite active clause; land final sentence on concrete domain entity or bounded metric |
| **ZH** | `深入探讨 / 深入剖析 / 深入挖掘 / 全方位 / 多维度` | `辨析`、`拆解`、`剥离`、`测定`、`核验`，或直接点明具体观测尺度与变量组 |
| **ZH** | `至关重要 / 不可或缺 / 赋能 / 彰显 / 凸显 / 核心抓手` | 删除空洞拔高形容词与公文套词，改用具体物理/生态/经济机制动词与效应量 |
| **ZH** | `此外 / 与此同时 / 不仅如此 / 值得注意的是 / 需要指出的是` | 删去句首连接副词拐杖，将前句核心领域实体前置作新句主语，或用精确转折（`反之`、`相比之下`、`即便如此`） |
| **ZH** | 句末伴随尾巴 `，从而进一步…` / `，进而实现…` / `，以此…` | 拆为独立单主谓短锚句，或直接陈述因果算子与受控边界（消除 `cjk_tokenizer` 槽位 `34/35` 堆积） |
| **ZH** | 段尾 `综上所述…` / `提供了重要支撑 / 奠定了坚实基础` | 段末必须落于本段已锚定的**具体领域实体二元组（2-hanzi bigram）**、机制或置信区间 |
| **ZH** | `> 20` 字长定语堆叠 + `的` / 连续 `-化/-性/-度` 名物化 | 拆解长定语包孕结构，改为主动动宾分句（对标 `research-narrative-studio` 中文句法门禁） |

---

## Step 3: Anti-Scaffolding & Natural 1D Narrative Architecture (CRITICAL!)

A first-time journal reader has **never seen your earlier drafts (`v1`, `v2.4`), chat discussions, or codebase stages**:
1. **Name Hypotheses, Headings & Figure Panels Strictly After Substantive Domain Mechanisms** (never `"Universal Input"`, `"Pure Regional H3"`, `"Stage-11"`, `"阶段11"`, `"通用基线"`, `"Spec 4"`, or `"Arm 3"` unless `"Arm"` is an actual experimental treatment defined in `Methods`).
2. **Absorb Baseline Controls & Sensor Safeguards Quietly into Theory & Methods**: State common control sets once cleanly in `Methods` and figure/table notes rather than chanting them in every heading.
3. **Purge Internal Project, Detector & Agent Identifiers**: Never expose internal folder/stage/tool codenames (`Stage-8`, `Exp-10C`, `Track 9B`, `Codex`, `Antigravity`, `ProseShield`, internal checkpoint tags) in manuscripts, SI, cover letters, or AI disclosures.
4. **Enforce Ex-Ante Hypothesis Purity ("假说要像假说，严禁把结论写成假说")**:
   - Forbidden inside formal `Hypothesis` / `假说` blocks: post-estimation multiples (`triple`, `double`, `threefold`, `half`, `most`, `翻三倍`, `两倍`), fitted decimals/percentages (`37.16 °C`, `-6.74%`), and empirical ring/quantile grids (`0–300 m`, `1-km`, `Q10–Q50 > Q90`).
   - Theoretical diagrams in `Theory` MUST label symbolic parameters (`0`, `d*`, `τ*`) rather than fitted empirical cutoffs.

---

## Step 4: `HoloCadence-1D` 3-Tier Dispersion, `IMRaD V-Trough`, 15-Channel IG & Bilingual `DAG` Closure

1. **Funnel Opening Rhythm**:
   - **Abstract Sentence 1 & Introduction Paragraph 1** MUST open with a clean, macro, jargon-free statement (`10–18` English words / `20–38` CJK chars, zero stacked acronyms or parenthetical metrics).
2. **Three-Tier Asymmetric Dispersion (Defeating Both `mid_bloat_20_32` & `Chopper-Bot`)**:
   - Interleave **`45%–60%` crisp Anchor sentences** (`8–16` words / `18–37` CJK chars) with **`28%–42%` measured Elaboration sentences** (`17–27` words / `38–63` CJK chars) **AND `5%–15%` extended multi-clause Derivation / Conditioning sentences** (`34–48` words / `80–112` CJK chars) where genuine methodological qualifiers or multi-stratum contrasts warrant hypotactic depth.
   - Actively **break consecutive `20–32`-word (`46–75` CJK char) medium-bloat runs** (`monotone_20_32_3run == 0`), maintain wide **`IQR >= 6.0` words** (full-paper target `8–15` words, matching the `14.5`-word human full-text baseline), and keep consecutive `<= 12`-word fragment pairs **`micro_staccato_burst < 0.25`**.
3. **Preserve the Canonical `IMRaD V-Trough` Across Sections**:
   - Never homogenize all sections to the same cadence: `Introduction` and `Discussion` must carry **wider sentence-length dispersion** (`IQR ~ 10–17` words) than compact procedural `Methods`, avoiding the flat post-LLM `U/J` trajectory.
4. **Channel-Specific Surgical Editing Guided by 15-Channel Native IG**:
   - When revising a flagged segment, follow its `HoloCadence-1D` `top_ig_drivers` (see Section 3 of `holocadence_1d_alignment_and_bilingual_guide.md`): e.g., strip post-comma `, V-ing` / `，从而…` tails for `comma_clause_density`, convert `-tion` / `-化` chains to active verbs for `nominalization_suffix_rate`, diversify clause starts for `clause_opening_phase`, and never merely swap synonyms when `diagnostic_quadrant == "STEALTH_LEXICON_SCRUBBED_AI_PATTERN"`.
5. **Bilingual Micro-Bridge Continuity & Bare-Demonstrative Ban**:
   - **EN**: Never open a sentence with bare `This / These / Those / It / Such` + verb after a `>= 3`-noun sentence — attach an explicit domain head noun (`This 25% habitat cliff...`).
   - **ZH**: Never open with bare `这表明 / 这些结果说明 / 该现象` after a multi-entity sentence — bind the explicit domain noun (`这一 25% 栖息地阈值…`, `上述 433 个刊内网格…`).
6. **Bilingual Paragraph-Final Entity `DAG` Sink Closure (`dag_sink_grounding >= 0.85`, `hollow_endings == 0`)**:
   - Every multi-sentence paragraph MUST maintain a forward entity-overlap path (English domain nouns or Chinese non-stopcharacter **2-hanzi entity bigrams**) from opening sentence to final sentence, landing on concrete domain entities, mechanisms, or quantities (`1.65×` episodic recency weight).
7. **Global Rolling-Context Editing & Single-Pass Anti-Over-Polishing Discipline**:
   - Revise **only** flagged segments (`HIGH_RISK_1PCT` / clustered `ELEVATED_RISK_5PCT`, bounded by Multi-Peak `Haar + Posterior-Gradient` switch points `switch_points_multi`) while keeping surrounding cross-section entity context visible. **NEVER** run recursive multi-pass AI rewrites on `HUMAN_CONSISTENT` prose.

---

## Step 5: Mandatory Two-Tier Pre-Delivery Verification (`HoloCadence-1D v2.2.0` Closed Loop)

> **Complementary Division of Labor**: Automated `HoloCadence-1D v2.2.0` + `DualScaleWMBE v1` + `Gate-0` provides an un-gameable bilingual structural & factual firewall, paired with Tier 2 full-manuscript scientific argument review.

1. **Tier 1A — Bilingual Clichés, Scaffolding, HARKing & `DualScaleWMBE v1` Audit (with Optional In-Process `--holocadence` Check)**:
   ```powershell
   uv run python -B "./scripts/audit_scaffolding_and_cadence.py" --strict-wmbe --holocadence --discipline EcoEnv --lexical-addon path\to\manuscript.md
   ```
   Verify `verdict == "PASS"`, `banned_cliche_hits == []`, `scaffolding_leak_count == 0`, `hypothesis_hindsight_leak_count == 0`, and `hollow_ending_paragraph_count == 0` (omit `--holocadence` for ultra-fast pure-stdlib surface + `WMBE` checks).

2. **Tier 1B — Bilingual `Gate-0` Fact/Sign/Unit/Citation Conservation & Revision Non-Degradation**:
   Whenever polishing or condensing an existing draft (`.md`, `.tex`, `.docx`), verify **100% numerical, negative-sign, inequality, unit, and citation conservation**:
   ```powershell
   rg-audit gate0 --source path\to\draft_before.docx --candidate path\to\draft_after.docx
   uv run python -B "./scripts/wmbe_and_gate0_cli.py" verify-revision --source path\to\draft_before.md --revised path\to\draft_after.md --output path\to\revision_verification.json
   ```

3. **Tier 1C — `HoloCadence-1D v2.2.0` Whole-Paper AI-Risk, `paragraph_adaptive` Localization & Multi-Peak `Haar` Switch Verification (`paper_ai_detector` MCP / Active CLI)**:
   For any **English (`en`), Chinese (`zh`), or Bilingual (`zh-en`)** manuscript or multi-paragraph section (`>= 4` narrative sentences), invoke the `paper_ai_detector` MCP tools (via [`paper-ai-detector`](https://github.com/chengqing198-lang/paper-ai-detector)):
   - **Pre-edit / self-audit triage**: Call `localize_high_ai_segments` or `scan_paper_ai_risk` with **`window_mode="paragraph_adaptive"`** (`6/2` mirror-reflected; guarantees **100% whole-document verdict invariance** while lifting single/dispersed paragraph `F1` by `2.24×–4.54×` and returning `switch_points_multi`), `genre="auto"`, matching `discipline` (`EcoEnv`, `BioMed`, `PhysEng`, `CompAI`, `EarthHydro`, `EconSoc`), and **`lexical_addon=True`** (for `2×2` Structure × Lexicon quadrant diagnosis). Revise **only** flagged high-risk passages using their 15-channel IG drivers.
   - **Post-edit verification**: Call `compare_revision_ai_risk` (`window_mode="paragraph_adaptive"`, `lexical_addon=True`) on before-vs-after drafts to confirm structural AI probability and flagged coverage dropped with **`0` `over_polish_warnings`** (always paired with Tier 1B `Gate-0`).
   - **Active `v2.2.0` CLI fallback** (when MCP tools are not loaded in the current session or when running batch CLI pipelines):
     ```powershell
     paper-ai-detector scan "path\to\manuscript.docx" --discipline EcoEnv --window-mode paragraph_adaptive --lexical-addon --json-out "work\ai_risk_scan.json" --html-out "work\ai_risk_report.html"
     ```

4. **Tier 2 — Full-Manuscript Semantic & Argument Clarity Readthrough**:
   Read the entire revised manuscript end-to-end (Abstract → Introduction → Methods → Results → Discussion) to verify deductive claim flow, cross-section entity continuity, and domain-specific precision beyond structural scores.
