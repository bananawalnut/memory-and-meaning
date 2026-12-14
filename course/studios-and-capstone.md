# Specialist studios and capstone

[Compare the four studio syllabi](README.md#studio-choices) · [Capstone table](README.md#capstone--original-research)

Choose A, B, C or D for programme weeks 85–96. Budget 14–16 hours per week. A studio produces a replication, a documented failed attempt or a defensible alternative analysis. Each ends with a defence. Then everyone completes weeks 97–108. The final project asks an original question beyond the replication. All human data work uses released material within its terms. A synthetic track is available in every studio.

## A · Meaning in context and human recordings

**Question.** How much of the cross-system signal can lexical cues and common timing explain? Prerequisites are W48, W65 and W71. Deliver a benchmark, a figure-level reproduction or simulation clearly identified as such, and a calibrated encoding audit. Competence means being able to defend the independence of a stimulus and a person.

### A01 · Define the linguistic contrast

**Study**  [Saussure · Linguistic value](https://fnst600.opened.ca/wp-content/uploads/sites/3247/2021/08/Saussure.pdf) Linguistic value · [Pilehvar & Camacho-Collados · WiC](https://arxiv.org/abs/1808.09121)

Write two situation descriptions that admit the same term and two where only one of two languages offers a single-word contrast. Give both a judgment and an action test.

### A02 · Audit the codebook

**Study**  [WiC data and paper](https://pilehvar.github.io/wic/) · Lab 02

Compare group size, positive rate and token overlap by noun and verb. Record duplicate contexts and unknown spans. Separate targeted study labels from your own guesses.

### A03 · Reconstruct a shortcut

**Study**  [Pilehvar & Camacho-Collados · WiC](https://arxiv.org/abs/1808.09121) baseline section · [Group cross-validation](https://scikit-learn.org/stable/modules/cross_validation.html)

Reimplement Jaccard overlap using a different parser. Compare row counts, hash, split and predictions with Lab 02. Vary one text normalisation only after replay.

### A04 · Representational test

**Study**  [Goldstein et al. · Word geometry](https://pmc.ncbi.nlm.nih.gov/articles/PMC10980748/) encoding analysis · [Kriegeskorte et al. · RSA](https://www.frontiersin.org/journals/systems-neuroscience/articles/10.3389/neuro.06.004.2008/full)

Compare a static lookup, context-only mean and target-context vector. Specify an independent test by paraphrase and a nuisance-only regression. For a simulation create true sense plus a stronger length feature.

### A05 · Human data inventory

**Study**  [Goldstein · Figure source files](https://zenodo.org/records/10658831) · [Author analysis notebook](https://github.com/hassonlab/247-plotting/blob/main/scripts/tfspaper_zeroshot.ipynb) · [Goldstein et al. · Word geometry](https://pmc.ncbi.nlm.nih.gov/articles/PMC10980748/) Fig 3 caption

Choose one series. Record file name, hash, headers, axis units, participant aggregation, missing values and transformations. Trace it to the figure. Identify unavailable intermediate data.

### A06 · Panel replication

**Study**  [Goldstein · Figure source files](https://zenodo.org/records/10658831) Fig3 workbooks · [Goldstein et al. · Word geometry](https://pmc.ncbi.nlm.nih.gov/articles/PMC10980748/) results

Rebuild one plot from the selected numeric series. Compare three fixed points and peak location after accounting for rounding. If inaccessible, simulate lagged responses as in the practical guide.

### A07 · Clock alignment

**Study**  [Nastase · Data guide](https://snastase.github.io/datasets/ds002345) · [MIT 9.40 · 10. Time Series](https://ocw.mit.edu/courses/9-40-introduction-to-neural-computation-spring-2018/resources/10/) · [Neuromatch · Tutorial 4: Autoregressive models](https://compneuro.neuromatch.io/tutorials/W2D3_LinearSystems/student/W2D3_Tutorial4.html)

Create a nine-bin toy timeline. Put impulses in bins 1 and 4 and shift responses two bins. Insert a block boundary after bin 4. Locate leaked lag windows.

### A08 · Models of a recording

**Study**  [Narratives data and terms](https://github.com/OpenNeuroDatasets/ds002345) · [Neuromatch · Tutorial 1: GLMs for Encoding](https://compneuro.neuromatch.io/tutorials/W1D3_GeneralizedLinearModels/student/W1D3_Tutorial1.html)

Construct design matrices for rate and timing alone, then add representation features. Align with stored acquisition times. For synthetic data add correlated noise. Report rank and observation count.

### A09 · Individual differences

**Study**  [Haxby et al. · Hyperalignment](https://pmc.ncbi.nlm.nih.gov/articles/PMC7266639/) · [Cross-person scene alignment](https://pmc.ncbi.nlm.nih.gov/articles/PMC12059663/)

Draw a person-by-story coverage matrix. Hold out one story, then one person separately. Mark calibration data. Simulate two individuals with scrambled measurement axes.

### A10 · Speaker and listener

**Study**  [Zada et al. · Speaker and listener](https://pmc.ncbi.nlm.nih.gov/articles/PMC11427153/) analyses of production and comprehension

Identify where the same stimulus enters both models. Design a shifted-segment, wrong-partner or topic-matched negative control. Explain what present and future words can encode.

### A11 · Uncertainty and audit

**Study**  [MIT 18.05 · Class 24 In-class Problems](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/resources/mit18_05_s22_class24_pset_pdf/) · Lab 05

Plot person-level effects with and without the most influential participant. Repeat for story families. Write a data-availability statement and report inconclusive cases.

### A12 · Defend the replication

**Study**  [Goldstein et al. · Word geometry](https://pmc.ncbi.nlm.nih.gov/articles/PMC10980748/) · [WiC data and paper](https://pilehvar.github.io/wic/)

Submit the lexical baseline replay, one figure or simulated pipeline, a leakage diagram, uncertainty and a proposed crossed contrast. Defend the maximum justified claim in eight minutes.


## B · Associative computation and model interventions

**Question.** When is one system's translated state useful to another? Requires W57 and W72. Deliver an equation-level replication, a frozen-readout comparison, and a controlled intervention. Use small matrices first. Public encoders are an optional extension.

### B01 · Specify the system

**Study**  [Krotov & Hopfield 2021 · Large associative memory](https://arxiv.org/html/2008.06996v3) §3.2 · [Ramsauer et al. · Modern Hopfield networks](https://arxiv.org/abs/2008.02217) energy and update

Draw a 4-memory, 3-feature matrix with a column query. Label dimensions of logits, softmax and output. Translate to Lab 07 row notation.

### B02 · Derive the update

**Study**  [Krotov & Hopfield 2021 · Large associative memory](https://arxiv.org/html/2008.06996v3) equations 13–16

Differentiate log-sum-exp and the quadratic. Compare one unit gradient step with retrieval at β=1. Check a central difference at a nonzero state.

### B03 · Exact symmetry

**Study**  Lab 07 · [MIT 18.06SC · Orthogonal Matrices and Gram-Schmidt](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/pages/least-squares-determinants-and-eigenvalues/orthogonal-matrices-and-gram-schmidt/)

Generate an orthogonal map by QR. Show commutation across 20 independent banks. Replace the map with a shear. Save the worst discrepancy.

### B04 · Temperature and interference

**Study**  [Ramsauer et al. · Modern Hopfield networks](https://arxiv.org/abs/2008.02217) · [Krotov & Hopfield 2016 · Dense associative memory](https://arxiv.org/abs/1606.01164)

Measure target retrieval after 1, 4 and 12 steps with β=1,4,16. Vary one pattern's similarity to a competitor. Plot correct, incorrect and unresolved counts.

### B05 · Learn the bridge

**Study**  [Williams et al. · Shape metrics](https://pmc.ncbi.nlm.nih.gov/articles/PMC10760997/) · Lab 03

Compare rotation, ridge and a rank-two map across 3, 10 and 40 paired anchors. Rotate independent test points. Give a deliberately rank-deficient anchor set.

### B06 · Functional test

**Study**  [Chen et al. · Feature transfer](https://papers.neurips.cc/paper_files/paper/2025/hash/4569a868e7aa891248832ec08445d071-Abstract-Conference.html) · Lab 10

Calibrate a frozen recipient with unmodified states. Translate from the source into the recipient. Report native, translated, shuffled and mean performance alongside activation magnitude.

### B07 · Controlled editing

**Study**  [Geiger et al. · Causal alignment](https://proceedings.mlr.press/v236/geiger24a) · [Hernán & Robins · Causal Inference](https://www.hsph.harvard.edu/miguel-hernan/causal-inference-book/) Ch 1

Predeclare one mediator and one unrelated property. Edit the source and translate the effect. Compare target editing in native coordinates. Include a matched random direction.

### B08 · Conditioning and causation

**Study**  [Ostrow et al. · Dynamical similarity](https://arxiv.org/abs/2306.10168) · [D2L · 11.1 The Transformer Block](https://d2l.ai/chapter_transformers/transformer-block.html)

Build a pair with identical state sets and different transition order. Compare distance histograms, one-step predictions and rollout errors. Check a time-scramble null.

### B09 · Semantic challenge

**Study**  [WiC data and paper](https://pilehvar.github.io/wic/) · [Moschella et al. · Relative representations](https://arxiv.org/abs/2209.15430)

Use a new ambiguous lemma family and crossed action prompts. Estimate maps on other words. Synthetic fallback uses two labelled state subspaces with conflicting nuisance associations.

### B10 · Layer and anchor uncertainty

**Study**  [Kornblith et al. · Similarity of neural representations](https://proceedings.mlr.press/v97/kornblith19a.html) · [Scikit-learn · Leakage](https://scikit-learn.org/stable/common_pitfalls.html)

Select the best layer on validation, then compare with choosing it retrospectively on test in a separate simulation. Record the optimism from sweeping 20 random candidates.

### B11 · Transport under loss

**Study**  [POT · Partial Wasserstein and Gromov-Wasserstein example](https://pythonot.github.io/auto_examples/unbalanced-partial/plot_partial_wass_and_gromov.html) · Lab 11

Remove one source feature and rerun transfer in both directions. Add the option to abstain at low confidence. Plot error against fraction retained.

### B12 · Defend the replication

**Study**  [Krotov & Hopfield 2021 · Large associative memory](https://arxiv.org/html/2008.06996v3) §3.2 · [Geiger et al. · Causal alignment](https://proceedings.mlr.press/v236/geiger24a)

Submit a derivation, numerical checks, intervention table, failure case and a short replication report. Identify one assumption violated by an ordinary Transformer block.


## C · Local geometry, topology and transport

**Question.** Can systems agree locally and still disagree globally? Requires W77–84. Deliver a diagnostic for non-identifiability and a comparison of local versus global translation. Use tiny enumerations if specialist libraries are unavailable.

### C01 · Symmetry and identifiability

**Study**  [MIT · Mathematics for Computer Science](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) relations · [Williams et al. · Shape metrics](https://pmc.ncbi.nlm.nih.gov/articles/PMC10760997/)

Enumerate all distance-preserving permutations of a square. Fix one corner and then a neighbouring corner. Count remaining mappings.

### C02 · Transport plan

**Study**  [POT · Computational Optimal Transport](https://optimaltransport.github.io/book/) Ch 2 · [POT · Gromov-Wasserstein example](https://pythonot.github.io/auto_examples/gromov/plot_gromov.html)

Write a feasible 3-by-2 coupling with uniform marginals. Compare two candidate costs. Explain how one source can split across targets.

### C03 · Relational matching

**Study**  [Kawakita et al. · Colour alignment](https://www.nature.com/articles/s41598-024-65604-1) method · [Cross-person scene alignment](https://pmc.ncbi.nlm.nih.gov/articles/PMC12059663/)

Brute-force all permutations of five points, minimising squared distance-matrix differences. Predict how a duplicated point changes the number of optima. Report the two best costs.

### C04 · Unmatched mass

**Study**  [POT · Partial Wasserstein and Gromov-Wasserstein example](https://pythonot.github.io/auto_examples/unbalanced-partial/plot_partial_wass_and_gromov.html)

Delete a category. Compare forced matching with a held-out option. Report unmatched mass and accuracy on retained items at two settings.

### C05 · Persistence by hand

**Study**  [Chazal & Michel · TDA](https://arxiv.org/abs/1710.04019) filtration · Lab 09

Construct an equilateral triangle of side 2. Increase closed-ball radius. Derive when edges and the common face appear. Compare the clique complex at the same pairwise cutoff.

### C06 · Noise and stability

**Study**  [GUDHI · Rips complex user manual](https://gudhi.inria.fr/python/latest/rips_complex_user.html) · [Chazal & Michel · TDA](https://arxiv.org/abs/1710.04019) stability

Sample a noisy circle and a density-matched filled disk at three sizes. For a paper version compare a hexagon and a hexagon with a centre. Repeat over seeds.

### C07 · Energy topology

**Study**  [Mirth et al. · Sublevel persistence](https://arxiv.org/abs/2011.00918) methods

Use the W80 chain. Add a constant, invert the sign and alter the adjacency. Which operations preserve barrier differences? Sketch the merge trees.

### C08 · Transport around a cycle

**Study**  [Hansen · Signed graphs §2.1](https://www.jakobhansen.org/publications/thesis.pdf) · [Hansen & Ghrist · Cellular sheaves](https://arxiv.org/abs/1808.01513)

Set signs (+,+,−) on a triangle. Change the local convention at one vertex and invert both adjacent signs. Check the cycle product and the possible ±1 assignments.

### C09 · Local compatibility

**Study**  [Stacks · §6.7](https://stacks.math.columbia.edu/tag/006S) · [Hansen & Ghrist · Cellular sheaves](https://arxiv.org/abs/1808.01513)

Make restrictions from two 2D domains to a shared scalar. Require first coordinate in one to equal second in the other. Calculate the constraint rank and dimension of consistent choices.

### C10 · Fit patchwise maps

**Study**  Lab 11 · [Haxby et al. · Hyperalignment](https://pmc.ncbi.nlm.nih.gov/articles/PMC7266639/)

Add actual overlapping items whose correct target agrees in both charts. Train local and global maps. Score those items separately from the single-domain cases.

### C11 · Consistency trade-off

**Study**  [Hansen & Ghrist · Cellular sheaves](https://arxiv.org/abs/1808.01513) · [Neuromatch · Tutorial 6: Model Selection: Cross-validation](https://compneuro.neuromatch.io/tutorials/W1D2_ModelFitting/student/W1D2_Tutorial6.html)

Fit a joint loss with overlap penalty λ times squared restricted disagreement for λ=0,1,100. Compare predictive error, disagreement, coverage and output variance.

### C12 · Defend the replication

**Study**  [Kawakita et al. · Colour alignment](https://www.nature.com/articles/s41598-024-65604-1) · [Chazal & Michel · TDA](https://arxiv.org/abs/1710.04019)

Submit one exact small example, one failure of identification and a local-map benchmark. State what evidence would justify a topological claim over a simpler metric one.


## D · Neurons, synapses and astrocytic state

**Question.** Which features of delayed, context-dependent retrieval require additional structure? Requires W54–60 and W83. Deliver a mechanism comparison and an evidence audit. This computational studio uses published results, code and synthetic state variables.

### D01 · Separate the endpoints

**Study**  [Williamson et al. · Recall](https://www.nature.com/articles/s41586-024-08170-w) · [Dewa et al. · Stabilisation](https://www.nature.com/articles/s41586-025-09619-2)

Draw separate timelines for learning, re-exposure, immediate readout and delayed retention. Mark the species, circuit, measured behaviour and source panel supporting each arrow.

### D02 · Inventory a model

**Study**  [Kozachkov, Slotine & Krotov · PNAS](https://pmc.ncbi.nlm.nih.gov/articles/PMC12130835/) §3 · [Neuron–astrocyte code](https://github.com/kozleo/naam)

Build a symbol table for neuronal, synaptic and process states, couplings, assumptions and measured quantities. Compare code and publication versions line by line for one update.

### D03 · Reduction and approximation

**Study**  [Kozachkov, Slotine & Krotov · PNAS](https://pmc.ncbi.nlm.nih.gov/articles/PMC12130835/) §§3.1–3.2 · [Krotov & Hopfield 2021 · Large associative memory](https://arxiv.org/html/2008.06996v3) §3.2

Find where a derivative is set to zero. Derive the steady state for τs′=x−s with constant x. Explain when substitution s≈x fails for a time-varying input.

### D04 · Tensor costs

**Study**  [Kozachkov, Slotine & Krotov · PNAS](https://pmc.ncbi.nlm.nih.gov/articles/PMC12130835/) resource discussion · [Mathematics for Machine Learning](https://mml-book.github.io/) Ch 2

For N=16,32,64 compute float32 storage of N² and N⁴ arrays. Implement the identity for the rank-one quartic contraction against a vector without storing a dense tensor.

### D05 · Paper replay

**Study**  [Neuron–astrocyte code](https://github.com/kozleo/naam) tutorial · [Kozachkov, Slotine & Krotov · PNAS](https://pmc.ncbi.nlm.nih.gov/articles/PMC12130835/) simulations

Record notebook revision, inputs, seeds and target example. Reproduce one small completion result, or use the exact factored contraction exercise if dependencies block reproduction. Name the scope honestly.

### D06 · Model competing histories

**Study**  Lab 08 · [Murphy-Royal et al. · Contextual guidance](https://pmc.ncbi.nlm.nih.gov/articles/PMC10990637/)

Compute overall accuracy, switch and repeat results. Express the trace feature as a linear combination of current and historical inputs. Change the switch rate to 0.5.

### D07 · Implement a coupled recurrence

**Study**  Lab 12 · [Neuromatch · Tutorial 3: Synaptic transmission - Models of static and dynamic synapses](https://compneuro.neuromatch.io/tutorials/W2D4_BiologicalNeuronModels/student/W2D4_Tutorial3.html)

Trace one pulse through the synaptic and pooled states. Predict the first nonzero pooled contribution. Verify current, delayed, generic and scrambled controls use the same observations.

### D08 · Interference and reinstatement

**Study**  Lab 12 · [Dewa et al. · Stabilisation](https://www.nature.com/articles/s41586-025-09619-2) Discussion

Add an observed context-change cue with reliability 0.5, 0.75 and 1. Supply it to every eligible model. Evaluate first recall, delayed accuracy and errors after reinstating the earlier domain.

### D09 · Resource matching

**Study**  [Kozachkov, Slotine & Krotov · PNAS](https://pmc.ncbi.nlm.nih.gov/articles/PMC12130835/) capacity discussion · Study 4

Count dynamic floats, learned and fixed parameters, operations, tuning trials and time for all arms. Match hidden size, then separately match runtime. Add a generic recurrent comparator.

### D10 · Observability

**Study**  [Neuromatch · Tutorial 4: Autoregressive models](https://compneuro.neuromatch.io/tutorials/W2D3_LinearSystems/student/W2D3_Tutorial4.html) · [Goldstein et al. · Word geometry](https://pmc.ncbi.nlm.nih.gov/articles/PMC10980748/) methods

Simulate measurements of x alone, lagged x, and (x,s,a). Compare held-out correspondence under three smoothing widths. Include a known hidden variable that is independent of the target.

### D11 · Specificity and ablation

**Study**  Study 4 · [Geiger et al. · Causal alignment](https://proceedings.mlr.press/v236/geiger24a)

Swap traces between matched simulated trials, reset them, permute memberships and perturb a control direction. Test which individual foil changes and whether all scores just flatten.

### D12 · Defend the replication

**Study**  [Kozachkov, Slotine & Krotov · PNAS](https://pmc.ncbi.nlm.nih.gov/articles/PMC12130835/) · [Williamson et al. · Recall](https://www.nature.com/articles/s41586-024-08170-w) · [Dewa et al. · Stabilisation](https://www.nature.com/articles/s41586-025-09619-2)

Present one verified calculation, a switch-by-delay table, a resource table and a rival account that still fits. State the next measurement that could separate rivals.


## Capstone · Weeks 97–108

**Entry.** One studio defence plus an approved question with an independent outcome. Budget 15–18 hours per week. A self-study candidate writes the protocol before viewing held-out outcomes and obtains an external review where possible. The course ends in a replayable finding, including a well-tested negative finding.

| Route | Starting open question | Minimal defensible contribution |
|---|---|---|
| A | Does a translation survive a switch from lexical overlap to unseen actions? | A new contrast family with a frozen nuisance comparison and an analysis of ambiguous cases |
| B | Does a state map that transfers the distinction also transfer its counterfactual effect? | A paired intervention in two small systems with a matched negative direction and a held-out family |
| C | Which partial correspondences can be identified when one system splits a category? | A symmetry counterexample plus an evaluated abstention or local-mapping method |
| D | Does structured history help recall beyond a generic trace under observed context switches? | A switch-by-delay benchmark with budget controls, a trace-swap ablation and credible rival explanation |

### C97 · Scope and novelty

**Study**  Chosen studio's two closest primary sources

Make a three-column table of prior result, unresolved assumption and proposed discriminating observation. Search the recent literature again and record search date and queries.

### C98 · Operational definition

**Study**  Study 0 and selected study

Define one primary estimand and two observations that would undermine your theory. Specify the community, task, time scale and observable. Draw the measurement process.

### C99 · Feasibility and access

**Study**  Data card template · [Group cross-validation](https://scikit-learn.org/stable/modules/cross_validation.html)

Freeze the eligible data version, access conditions, counting unit and group IDs. Run a tiny pilot with development data. Estimate time, memory and storage.

### C100 · Precision and plan

**Study**  [OSF · Preregistration](https://www.cos.io/initiatives/prereg) · [Neuromatch · Tutorial 3: Confidence intervals and bootstrapping](https://compneuro.neuromatch.io/tutorials/W1D2_ModelFitting/student/W1D2_Tutorial3.html)

Simulate sampling under a null, a worthwhile improvement and a confounded effect. Set the decision rule, correction family and stopping point. Date the protocol.

### C101 · Blind baseline

**Study**  Selected lab and original methods

Reproduce the strongest simple comparator and a positive control. Exchange instructions with a peer. Keep the test partition sealed.

### C102 · Counterexample

**Study**  [Scikit-learn · Leakage](https://scikit-learn.org/stable/common_pitfalls.html) · [Williams et al. · Shape metrics](https://pmc.ncbi.nlm.nih.gov/articles/PMC10760997/)

Introduce a leakage path, label permutation or symmetric ambiguity into a copy of the pilot. Show a naive score that passes and a diagnostic that fails.

### C103 · Implement the extension

**Study**  Studio primary method

Fit the proposed model within a fixed budget. Save configurations, software versions, intermediate shapes, resource use and training-only transformations.

### C104 · Independent gate review

**Study**  Claim and run templates

Have a reviewer or delayed self-audit reconstruct the split and review a blind report shell. Freeze all choices, including figure axes and exclusions.

### C105 · Confirmatory run

**Study**  Frozen protocol

Run the locked comparison once. Save allowable predictions, uncertainty by correct unit and all failures. If a serious bug invalidates the test, log it and seek a fresh confirmatory sample.

### C106 · Robustness and rival explanations

**Study**  Chosen negative controls

Evaluate planned perturbations, off-target behaviour, coverage, error strata and sensitivity. Put extra analyses in an exploratory appendix.

### C107 · Independent replay

**Study**  Release checklist

Rebuild on a clean environment. Compare hashes or declared numerical tolerances. Write a 2,500–4,000 word report and a 200-word plain-language abstract.

### C108 · Defence and handover

**Study**  Capstone rubric

Give a 12-minute defence and answer 10 minutes of objections. Deposit the permitted package locally, name unresolved assumptions and write the next discriminating experiment.
