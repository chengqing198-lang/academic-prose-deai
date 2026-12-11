# HoloCadence-1D (`v2.2.0`) Alignment, 15-Channel IG Repair Matrix & Bilingual (`en`/`zh`/`zh-en`) Craft (`v2.3`)

This reference bridges **detection** (`HoloCadence-1D` in `paper-ai-detector v2.2.0`, calibrated on `1,065,777` century articles, `94,895` JATS XML full texts, `3,067` degree theses, and `2,520` `Qwen4-35B-A3B` 12-topology paragraph-spliced manuscripts) and **revision** (`academic-prose-deai v2.3`).

---

## 1. Why Lexical Scrubbing & Naive Short-Sentence Chopping Both Fail

1. **The `2024–2026` Scissors (`STEALTH_LEXICON_SCRUBBED_AI_PATTERN`)**:
   - Post-2023 authors and frontier models (`Qwen4-35B-A3B` emits `0.00` Tier-1 RLHF buzzwords per paper even without stealth prompting) easily strip flagged word stems (*delve, underscore, pivotal*, or Chinese `赋能, 彰显, 深入探讨`).
   - Yet autoregressive nucleus/preference decoding acts as a **1D low-pass filter**: it concentrates sentences in the **`20–32`-word (`46–75` CJK char) medium band**, chains symmetric post-comma participial/resultative clauses (`, V-ing` / `，从而/进而…`), flattens the canonical **`IMRaD V-trough`** into an elevated `U/J` curve, and appends generic paragraph-final commentary.
2. **The Opposite `Chopper-Bot` Trap**:
   - Mechanically splitting every sentence into uniform `<= 12`-word fragments collapses `IQR`, spikes `micro_staccato_burst`, increases human backward regressive eye movements (`+0.46 pp`), and starves the human-characteristic **`long_elaboration_ge40`** channel (`-0.3906` loading on century manifold $\psi_1$).

---

## 2. Three-Tier Asymmetric Dispersion & `IMRaD V-Trough` Sectional Law

Instead of capping all sentences below `26` words or writing uniform `25`-word blocks, match authentic pre-LLM journal rhythm:

| Prose Tier | English Word Span | Chinese Character Span (`~2.35` chars/word) | Target Share | Functional Role |
|---|---|---|---:|---|
| **Tier A — Crisp Anchor (`crisp_anchor_le16`)** | `8–16` words | `18–37` CJK chars | `45%–60%` | Direct empirical claim, falsification pivot, regime boundary, or crisp transition |
| **Tier B — Measured Elaboration** | `17–27` words (break `20–32`w `3-runs`!) | `38–63` CJK chars (break `46–75`-char `3-runs`!) | `28%–42%` | Mechanism step, paired comparison, or bounded estimate with CI |
| **Tier C — Extended Derivation (`long_elaboration_ge40`)** | `34–48` words | `80–112` CJK chars | `5%–15%` | Multi-clause econometric conditioning, physical derivation, or multi-stratum contrast |

### Section-Aware `IMRaD V-Trough` Modulation
 Across `8,945` complete paired pre-LLM `IMRaD` full texts ($\chi^2 = 4,078.44, p < 10^{-300}$):
- **`Introduction` & `Discussion`**: Maintain **wide dispersion** (`IQR ~ 10–17` words; `~24–40` CJK chars), alternating crisp `8–14`-word framing anchors with multi-clause literature contrasts or mechanism syntheses.
- **`Methods`**: Tighten naturally into compact, concrete procedural specifications (avoiding ornate rhetoric while varying sentence openings by actor/instrument/equation).
- **`Results`**: Lead paragraphs with a crisp qualitative/directional finding anchor (`<= 16` words), follow with exact uncertainty-bounded evidence, and land on concrete domain entities/quantities.

---

## 3. 15-Channel `HoloCadence-1D` Midpoint IG → Surgical Prose Repair Matrix

When `localize_high_ai_segments` (`window_mode="paragraph_adaptive"`) flags a paragraph, inspect its `top_ig_drivers` and apply **only** the matching syntactic counter-operations:

| `HoloCadence-1D` Channel | Pathology Signal | Surgical English Counter-Operation | Surgical Chinese (`zh`) Counter-Operation |
|---|---|---|---|
| `sent_word_count` / `mid_bloat_20_32` | `>= 3` consecutive `20–32`w (`46–75` CJK char) medium sentences | Split one bloated sentence into a `10–14`w claim anchor + an `18–26`w or `>= 36`w evidence clause | 拆开连续 `46–75` 字中长句：首句用 `20–32` 字直陈核心判断，次句展开实证约束或推导 |
| `crisp_anchor_le16` (deficit) | Zero short anchors across a paragraph | Insert `1–2` direct single-clause `8–15`w empirical anchors | 插入 `1–2` 句 `18–35` 字单主谓短锚句（如「这一折点在 122 年基线中从未出现。」） |
| `long_elaboration_ge40` (deficit or excess) | Uniform chopping (`0%` `>= 35`w) OR wall-to-wall `45`w sentences | Retain `1` well-structured `35–45`w subordinate/comparative sentence (`whereas / although`) per `6–10` sentences, flanked by crisp anchors | 每段保留至多 `1` 句含严密条件/对照从句的复合长句（`80–105` 字），前后配短锚句拉开四分位距 |
| `comma_clause_density` | Symmetric post-comma participial tails (`, thereby reducing...`, `, highlighting...`) | Cut `, V-ing` tail adjuncts; promote real mechanisms to finite active verbs | 删去句末对称伴随尾巴（`，从而进一步…`、`，进而实现…`、`，以此…`），改为独立有限动词分句 |
| `semicolon_colon_dash` | Mechanical semicolon/em-dash rhythm padding | Reserve `:` / `;` / `—` strictly for genuine two-arm contrast or formal list specification | 冒号、分号与破折号仅用于真实双臂对照或指标列举，禁作节奏填充 |
| `nominalization_suffix_rate` | Stacked `-tion/-ment/-ity/-ness` abstract noun chains | Convert nominalizations into concrete domain subjects + active verbs (*"canopy loss erodes..."* vs *"the erosion of..."*) | 消除连续 `-化/-性/-度` 抽象名物化堆叠与 `> 20` 字长定语 + `的`，改为主动动宾结构 |
| `passive_aux_participle_rate` | Monotone `is/are + V-ed` passive voice across sentences | Alternate passive measurement clauses with active physical/experimental actors | 减少连续 `被/受/由/得以` 被动句式，直接以观测对象、物理过程或实验处理作主语 |
| `quant_citation_density` | Purely verbal claims lacking empirical or bibliographic anchors | Bind claims to exact quantities, units, CIs, or primary citations (never hallucinate new numbers!) | 将空泛定性判断绑定到既有实测数值、单位、区间或原始文献引文（严守 `Gate-0` 零虚构） |
| `subordinate_clause_rate` | Flat parataxis (`and ... and ...`) or identical `which` chains | Vary hypotactic framing (`whereas`, `insofar as`, `although`, inverted `Had X, Y would...`) | 交替使用精确逻辑从句（`尽管…但…`、`一旦…即…`、`相较于…`），避免全段平铺并列 |
| `bare_demonstrative_opener` | Sentence-initial `This / These / It / They` + verb | Attach the explicit domain head noun (`This 2.7% convergence gap...`, `These 433 journal cells...`) | 禁止多实体句后裸用 `这表明 / 这些结果说明 / 该现象`，必须绑定具体领域名词（`这一 433 刊内残差…`） |
| `discourse_connective_opener` | Sentence-initial `Moreover / Furthermore / Additionally / Notably` | Delete adverbial crutches; bridge via shared domain entity in early subject slot | 删去句首 `此外 / 与此同时 / 值得注意的是 / 不仅如此`，改用前句核心实体词前置承接 |
| `clause_opening_phase` | Repeating identical `[Det + Adj + Noun + Verb]` starts | Vary openings across domain subject, prepositional scope (`Across 75 journals,`), or temporal condition | 打破连续「通过… / 基于… / 本研究…」同构起首，交替以空间尺度、时间窗口或机制主语开篇 |
| `clause_body_phase` | Template-like mid-sentence `of the ... in the ...` chains | Replace prepositional filler chains with exact domain modifiers or active clauses | 压缩句中冗余介词套嵌（`在…的背景下 / 对于…而言`），直陈变量关系 |
| `sentence_tail_closure_phase` | Generic commentary endings (*"Overall, these findings..."*) | Land the final clause on a concrete domain entity, physical bound, or measured quantity (`DAG` sink) | 严禁以 `综上所述 / 具有深远意义 / 奠定坚实基础` 收尾；段末必须落于具体领域实体二元组或定量边界 |

---

## 4. `2×2` Structure × Lexicon Diagnostic Quadrant Protocol (`--lexical-addon`)

Always mount `lexical_addon=True` (`--lexical-addon`) during pre-submission self-audit to inspect both axes simultaneously:

1. **`OVERT_UNSCRUBBED_AI_PATTERN`** (High 1D Structural Risk + Elevated RLHF Buzzwords):
   - Purge Tier-1/2 clichés (Step 2) **and** reshape 1D sentence dispersion + paragraph `DAG` endings in a single integrated pass using the 15-channel IG drivers above.
2. **`STEALTH_LEXICON_SCRUBBED_AI_PATTERN`** (High 1D Structural Risk + Zero/Low RLHF Buzzwords):
   - **Do NOT hunt for more synonyms!** Lexical replacement has zero effect here. Break `20–32`w (`46–75`-char) monotone runs, remove post-comma `, V-ing` / `，从而…` tails, restore `IMRaD V-trough` contrast, and ground paragraph endings on concrete domain entities.
3. **`FORMULAIC_PHRASEBANK_HUMAN_PATTERN`** (Human-Consistent 1D Structure + Elevated Surface EAP Connectors):
   - Safe structurally (`HoloCadence-1D` protects ESL phrasebank prose from false alarms); lightly trim repetitive `Moreover / 此外` connectors for stylistic polish without disturbing sentence rhythm.
4. **`HUMAN_CONSISTENT_BOTH`** (Clean on Both Axes):
   - **STOP EDITING.** Never run extra AI "polishing" passes on clean prose (`anti-over-polishing` law).
