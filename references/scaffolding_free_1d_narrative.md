# Scaffolding-Free 1D Academic Narrative Guide ("去改稿脚手架与一维自然学术叙事规范")

## 1. Why "Development Scaffolding" Leaks into AI-Assisted Manuscripts

During multi-round empirical research, authors and agents communicate in **operational diff language**:
- *"Make narrow waterways a mandatory universal baseline input across all models."*
- *"Move turbidity out of H3 into the universal baseline, and make H3 purely test inter-city regional differences."*
- *"Add the Stage-11 pocket test and control for 3D height everywhere."*

An unguarded LLM translates those **meta-instructions about changing the codebase** directly into **manuscript surface labels**—producing headings like *"Universal Green–Blue–3D Baseline ($H_2$)"*, *"Pure Inter-City Regional Regimes ($H_3$)"*, *"Univ. Blue+3D Active"*, or *"Stage-11 Pocket"*.

To a journal editor or referee reading linearly from Page 1 to Page 15 along the **1D discourse spine**, these meta-modifiers are jarring and unnatural:
1. **Ontological violation**: In a standalone paper, your baseline control vector is simply *the model*. Calling it *"the universal baseline input"* begs the question *"universal as opposed to which earlier draft?"*
2. **1D boundary meta-spikes**: Stuffing specification flags (*Universal, Pure, Explicit, Unified, Baseline-Adjusted*) into `Section 4` headings and figure panel titles obscures the actual **economic or ecological mechanism** being tested.

---

## 2. Concrete Translation Table: Dev Discussion → Natural Journal Narrative

| Internal Research / Prompt Discussion (Keep in Code & Audit Logs ONLY) | Bad Surface Leak in Manuscript (FORBIDDEN) | Authentic, Self-Contained Journal Narrative (REQUIRED) |
|---|---|---|
| *"Make narrow waterways & 3D canopy universal inputs across all models"* | `\subsection{Universal Green–Blue–3D Baseline, Tenure Wedges... (H2)}` | `\subsection{Tenure Wedges, Cross-Sector Sorting, and the Industrial Land Placebo (H2)}` (with waterways & 3D height introduced naturally in `Eqs. 2–3` and `Section 3.1`) |
| *"Keep H3 100% purely for inter-city regional heterogeneity"* | `\subsection{Pure Inter-City Regional Regimes (H3)}` / `Pure regional H3 splits cities...` | `\subsection{Thermal Thresholds, Air Haze, and Rainfall Concentration Regimes (H3)}` / `Across climate zones, canyon heat, air haze, and storm concentration split city elasticities.` |
| *"Every figure panel uses the universal blue+3D spec"* | `(a) H2: Universal Cross-Sector` / `Unit rent (Universal input, H2)` / `(Univ. Blue+3D)` | `(a) H2: Cross-Sector Sorting` / `Unit rent: 3D canopy (H2)` (state common controls once in the figure caption or table note) |
| *"Include the Stage-11 green pocket comparison in SI Table S5"* | `Stage-11 Pocket (No Blue)` | `Bundled vs. Pure Green Pocket (Unadjusted)` (explain the unadjusted baseline in a clean table note, zero internal folder numbers) |

---

## 3. Four Golden Rules for 1D Linear Pacing

1. **One Role Per Section Along the 1D Spine**:
   - `Section 2 (Theory)`: Define agents, biophysical/economic equations, and refutable domain hypotheses (`H1–H4`).
   - `Section 3 (Research Design & Data)`: Define cohorts, sensors, orthogonalization, and baseline covariates once and completely.
   - `Section 4 (Empirical Results)`: Organize subsections strictly by `H1 -> H2 -> H3 -> H4` substantive mechanisms; let empirical numbers speak without repeating methodology slogans in every heading.
   - `Section 5 (Discussion & Policy)`: Synthesize lived regional/institutional meaning, policy design, accounting rules, and caveats.
2. **Caption vs. Panel-Title Separation**:
   - **Panel titles** (`<= 4–5` words) name **what is plotted** (`(a) H2: Cross-Sector Sorting`, `(b) H3: Thermal Threshold`).
   - **Figure captions & table notes** record **econometric conditioning** (*"Models control for 3D building height, narrow-waterway optical clarity, and urban renewal; clustered on H3 res-7 folds"*).
3. **Never Contrast Against Unpublished Drafts**:
   - Contrast your specification only against **published literature benchmarks** (e.g., *"Unlike coarse 10-m binary water masks that miss 82.9% of narrow canal frontages, sub-pixel optical unmixing reveals..."*), never against your own internal revisions.
4. **Zero Numerical Compromise**:
   - Stripping scaffolding meta-language must leave every regression specification, estimate, standard error, sample size, and `p`-value 100% intact.

---

## 4. Epistemic Temporal Order Along the 1D Spine: Ex-Ante Hypotheses vs. Ex-Post Findings ("一维认知时序：假说要像假说，严禁把结论写成假说")

In AI-assisted drafting or multi-round revision, the agent already sees the empirical results (`3× mediation share`, `0–300 m decay`, `37.16 °C threshold`, `62.3% wealth loss`, `Q10–Q50 > Q90`) before writing `Section 1 (Introduction)` and `Section 2 (Theory & Hypotheses)`. Projecting those empirical magnitudes backward into `Hypotheses` violates scientific epistemic order (creating a glaring *HARKing* / hindsight tell):

| Epistemic Violation Type | Bad Hindsight-Contaminated Text (FORBIDDEN in `Hypotheses` / Pre-Theory Intro) | Authentic Ex-Ante Theoretical Formulation (REQUIRED) |
|---|---|---|
| **Empirical Multiples in Hypothesis (`triple`, `double`, `most`)** | *"`H2`: School-free rentals show larger canopy elasticities and **triple** the ecological mediation share..."* / *"`H4`: Commercial plazas erode **most** potential ecological wealth."* | *"`H2`: Excluding bundled school quotas and land options, residential leases exhibit larger ecological semi-elasticities and a **higher** ecological mediation share than home resales."* / *"`H4`: Impervious plaza co-development **substantially diminishes** partial-equilibrium ecological welfare."* (Report *"triple"* and *"62.3%"* in `Section 4 Results`!) |
| **Empirical Ring / Buffer Cutoffs in Hypothesis (`0–300 m`, `1-km`)** | *"`H1`: Pure-ecological parks cool adjacent **0–300 m** blocks... Bundled parks inflate **1-km** prices..."* | *"`H1`: Permeable, unbundled parks cool **adjacent residential blocks with steep distance decay**, whereas commercial hardscape blunts or reverses local cooling ($C_i > C^*$) while inflating **nearby** housing prices via co-renewal."* (Introduce `0–300 m` and `1 km` rings in `Section 3 Research Design`!) |
| **Empirical Quantile Grids in Hypothesis (`Q10–Q50 > Q90`)** | *"`H4`: Public cooling gains favor lower-to-median wealth households (**$Q_{10}$–$Q_{50} > Q_{90}$**)."* | *"`H4`: Because affluent households substitute private indoor cooling and gated gardens for public street shade, proportional amenity premia **decline toward upper housing-wealth strata**."* |
| **Fitted Cutoffs on Theory Diagrams (`Fig. 1`)** | Marking `300 m` and `37.2 °C` directly on `Section 2` analytical curves | Marking symbolic theoretical parameters (`d*` decay scale, `τ*` critical thermal regime cutoff) in `Fig. 1`, then estimating `300 m` and `37.16 °C` in `Section 4` |
