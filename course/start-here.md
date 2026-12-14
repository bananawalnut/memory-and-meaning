# Memory and Meaning

## From a first equation to an original research contribution

**Can a translation carry what a concept does from one nervous system or model to another?** A rotation can preserve every dot product while placing each memory at unfamiliar coordinates. A speaker can choose the right word while drawing a different distinction from a listener. This course teaches how to tell those cases apart.

This is a proposed research and teaching programme for independent study or a cohort. The schedule assumes no university mathematics, programming, neuroscience or formal linguistics. It is paced for a part-time learner. The courses linked throughout supply selected public lessons. The exercises, synthetic examples, pacing, thresholds and assessment system here are original course design choices.

**Start today.** Choose a [starting point by background](README.md#starting-points) or take the placement check below. If you need the bridge, [match your missed questions to a lesson](README.md#maths-placement). Otherwise begin at W01. If you have prior experience, check the [requirements for later entry](README.md#later-entry). Read the worked lesson before your first code session.

## A route through the course

| Stage | Programme weeks | Time per week | Outcome |
|---|---|---|---|
| Optional bridge | P01–P08 before entry | 6–8 h | Arithmetic, equations, coordinate plots, logs, unit circle |
| Year 1 · Terms 1–3 | 1–36 | 10–12 h | Language study, Python, proof, linear algebra, calculus and dynamical systems |
| Year 2 · Terms 4–6 | 37–72 | 12–15 h | Statistical inference, neural computation, memory, ML and transfer |
| Year 3 · Term 7 | 73–84 | 12–15 h | Geometry, transport, topology, sheaves and dynamics |
| Year 3 · Term 8 | 85–96 | 14–16 h | Choose one studio. A, B, C or D numbers replace these weeks. |
| Year 3 · Term 9 | 97–108 | 15–18 h | A bounded original experiment, paper, defence and replay |

The standard route has 108 teaching weeks, about 1,284–1,560 hours of work plus 48–64 hours if taking the bridge. Schedule three 12-week terms per year. Place at least two weeks of catch-up and assessment between terms. Divide remaining weeks between rest, peer review and resits. At six hours a week divide each teaching week into two or three calendar weeks. Budget more time when the school material is unfamiliar. Experience can shorten the path by demonstration. It takes longer to become an independent expert in all four tracks.

**Where to read.** The research programme is the destination. A beginner can read its opening question and evidence table, then return to the equations after W36. The [weekly tables](README.md#later-entry) link to each lesson and lab. The studio guide and capstone take over after W84. The practical guide contains the lab instructions, worked examples, replication briefs and reusable forms. The answer book contains the checkpoints and captured run outputs.

## Placement without credentials

On paper, without a calculator on the first pass, do ten short tasks.

1. Evaluate −3 × 4 + 5.
2. Add 1/2 and 1/3.
3. Express 9 out of 12 as a percentage.
4. Solve 4x + 1 = 17.
5. Evaluate f(3) for f(x)=2x²−1.
6. Give the slope joining (0,1) to (3,7).
7. Find the length of (3,4).
8. Solve 2ˣ=16 and explain what log₂ means.
9. Solve x+y=5 and x−y=3.
10. Give the coordinates of a quarter turn anticlockwise from (1,0).

**Scoring.** Check your answers against the [placement key](answer-book.md#placement-key). Begin at W01 with at least 8 correct including questions 2–5 and 8. Patch individual gaps before W13. If either condition is unmet, [start at your earliest gap](README.md#maths-placement) and continue through P08. On P08, score at least 8/10 including rates and equations. If whole numbers are uncomfortable, complete [OpenStax · 1.1 Introduction to Whole Numbers](https://openstax.org/books/elementary-algebra-2e/pages/1-1-introduction-to-whole-numbers) and draw integer number lines before P01. Read one lesson twice if mathematical English is new. No calculus, code or symbolic logic is assumed at placement.

## How a week works

A typical 12-hour week has two hours of assigned reading or video, two of worked mathematics, two of unaided exercises, three of practical work, one of error correction, one of peer or delayed self-review and one of write-up. In later terms put extra time into replication. Each week, produce a calculation or annotated passage, one executable or inspectable artefact, and a 150-word account of the strongest justified conclusion and one rival explanation. Store each week's materials under its own week code.

**Use the links selectively.** MIT identifiers denote the term-specific OCW pages, CS50P links supply a lecture week and open problems, Neuromatch links provide guided tutorials, and EPFL and Dive into Deep Learning supply worked chapters. Use the indicated segment first. If several are listed, devote at most 90 minutes to the first and use the rest as references. A paper assignment means its named section, figure or methods paragraph. Use the abstract plus the named figure when publisher access is limited. Downloading a ZIP from MIT may lead first to an OCW download page. The written questions can be worked independently of MATLAB. For optional D2L or Neuromatch notebooks, follow their own environment setup separately. The local labs use only Python and NumPy.

**Reading scientific work.** On a first pass write down the question, unit and outcome. On a second pass trace one result to its inputs. On a third pass ask what else could cause it. Make one evidence card per assigned primary paper. Mark each sentence as an observation, inference, modelling assumption or proposed test. Record whether you read an abstract, figure, section or full text.

### First lesson to teach or study

**0–15 minutes.** Read “They walked down to the bank” without additional context. Write two plausible next actions. Add “to watch the ducks” and ask which action changes. An observable answer could be choosing between “watch the water” and “ask for a loan”. The action makes interpretation testable, although a stereotype can also guide the response.

**15–35 minutes.** Underline the signifier. Draw the scene, record a candidate concept, and circle what refers to a specific thing. Compare “the bank might open tomorrow” with “the bank is eroding”. List terms that could replace the target and terms that would alter the meaning. Explain what is learned from co-occurrence and what requires task knowledge.

**35–60 minutes.** Save the following as first.py. In Python, text inside quotes is a string. An equals sign binds a name to a value. A function such as print performs an operation on its arguments. Run the file, then change the context and the answer while leaving the target fixed.

```python
word = "bank"
context = "She sat beside the reeds."
answer = "river edge"
print(word, context, answer)
```

**60–75 minutes.** Exchange the context alone with a partner, or hide the answer and revisit tomorrow. Record whether the answer was obvious, what gave it away and a counterexample. The program prints an annotation you supplied. It has learned nothing from the example.

**75–90 minutes.** Exit ticket. Write a sentence using the same spelling that defeats your rule. Propose one sentence with different wording that preserves the intended concept. Explain why these two tests ask different questions. Continue with W01's CS50P exercise and reading independently.

## Self-study and cohort delivery

For a cohort, use one 90-minute seminar, one two-hour practical and a 45-minute methods clinic each week within the stated hours. In the seminar, take 10 minutes for blind retrieval, 20 for a derivation, 20 for an example, 25 for a rival explanation and 15 for an exit task. In the practical, rotate the roles of implementer, sceptic and reproducer every week. The sceptic proposes a test before seeing the result. The reproducer works from the written instructions. From Term 4 keep one person responsible for the sealed final partition.

For self-study, keep a separate predictions file with date and expected direction, work from an empty file once per fortnight, then compare with the reference. Reopen a week after 2, 7 and 28 days. On each review solve a changed example and classify the error as notation, calculation, design, implementation or interpretation. A delayed solo replay should be identified as such. For the capstone, seek an independent reader for the methods and a clean replay before using the phrase independently reproduced.

## Mastery and assessment

Each of Terms 1–7 has a portfolio worth 25 points, unaided derivation or reasoning worth 20, lab and replay worth 30, and the week-12 transfer assessment worth 25. The portfolio consists of the strongest three weekly submissions plus the error log. For each category give full credit for complete, correct and independently checkable work, three quarters for a sound result with a minor omission, half for a correct start with missing verification, and zero for missing or irrecoverable work. Round only the final mark.

**Progression rule.** Reach 80/100 overall and at least 70% of each category. Resolve every blocking error even if the aggregate mark passes. Blocking errors are train/test leakage, a result that cannot be traced to its inputs, an inference using the wrong independent unit, unsupported biological or semantic claims and undisclosed exclusions. Rework the failed component on a fresh example, explain the original error and repeat the check one week later.

| Gate | Unseen reassessment task | Required evidence |
|---|---|---|
| Term 1 | A new ambiguous word and an invalid record | Parse, reject, label and explain uncertainty |
| Term 2 | An unseen rotation and rank loss | Recover the rigid map and exhibit a collision |
| Term 3 | Changed timestep or gain | Predict and verify the stability outcome |
| Term 4 | Repeated measures with hidden grouping | Identify the independent unit and repair the split |
| Term 5 | New weights or a changed update order | Derive an energy, test a failure and respect species limits |
| Term 6 | A well-aligned cloud with a failed readout | Distinguish geometry, predictive accuracy and function |
| Term 7 | A symmetric graph or a partial correspondence | Demonstrate ambiguity and a test that can break it |

**Studio marking.** Replication fidelity 30, control design 25, uncertainty and interpretation 20, runnable handover 15 and defence 10. Require 80 and a passing control audit. Each student defends their own contribution in a cohort. A documented failed replication can earn full credit when the discrepancy is isolated and no unjustified result is claimed.

**Capstone marking.** Original question and literature delta 15, operational definitions and design 15, mathematical correctness 15, baselines and controls 15, inference 15, reproducibility 15, writing and defence 10. Give each dimension the same completeness bands used above. Require 80 overall, 12/15 in reproducibility, design and inference, and no blocking errors. Merely executing the supplied solution earns replication credit only. The final claim must survive the strongest passing negative control or be explicitly narrowed.

## First contributions

| Earliest point | A useful contribution | Acceptance test |
|---|---|---|
| W06 | A contrast card with two contexts, a foil and an ambiguity note | A second reader can state the intended contrast and can challenge a label |
| W12 | Pilot parser and split validator | Deliberate duplication and family leakage are rejected |
| W24 | A geometric counterexample | Another learner regenerates it and explains why the chosen metric misses failure |
| W48 | Leakage and uncertainty audit | Recovered group counts and correct resampling change or confirm an inference |
| W60 | A paper-to-equation check | Assumptions, units, version and error are visible |
| W72 | A frozen-receiver or figure replay | Original scope, tolerance and observed deviations are reported |
| W84 | Studio proposal with matched baseline | A reviewer can name the exact observation that would reject it |
| C108 | Original bounded finding | Clean replay, limitations and an independently inspectable result |

## Map from mathematics to the research questions

| Tool | Use it when | First test | Stop or simplify when |
|---|---|---|---|
| Linear algebra and invariance | Coordinates differ | Known rotation, then lost dimension | A simple nuisance predictor explains the apparent alignment |
| Statistics and experimental design | Estimating transfer | Grouped holdout, uncertainty and baseline | Groups leak or signal reliability is unknown |
| Differential geometry and local charts | Distortion varies by region | Compare local Jacobians and a shared test set | A rigid map performs equally well |
| Optimal transport | Corresponding items are unknown | Test a symmetric triangle before real matching | Many couplings fit and no extra constraint distinguishes them |
| Dynamical systems | Retrieval unfolds over time | One-step and rollout transfer with a clock | Static or mean predictions match the result |
| Topology and sheaves | Global structure or incompatible partial maps matter | Density null, restrictions and bridge items | The structure follows from construction alone |
| Computational neuroscience and glia | A neural snapshot fails to predict recall | Compare histories, gating, observation noise and costs | Generic history reproduces the claimed mechanism's gains |

This course trains entry into collaborative research. Full mathematical proof work, clinical inference, experimental physiology and advanced causal identification require additional specialist training.
