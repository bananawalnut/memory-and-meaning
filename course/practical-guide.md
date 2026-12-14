# Practical guide and worked problems

## Run your first lab

Clone the repository or unpack its [ZIP archive](https://github.com/bananawalnut/memory-and-meaning/archive/refs/heads/main.zip). The folder named labs contains the scripts and a small original file of example sentences. Begin with Python 3.11 or later. If Python is new, [Python for beginners](https://www.python.org/about/gettingstarted/) and [CS50P · set-up](https://cs50.harvard.edu/python/) show the first steps. An editor such as IDLE can run a saved script with Run Module. In a terminal, open the unpacked course folder and run these lines one at a time. On Windows use py in place of python3. If you opened the labs folder directly you can skip the first line.

```sh
cd labs
python3 --version
python3 00_pilot.py
python3 01_first_steps.py
```

The first command changes folder. The second prints your interpreter version. The next two check the pilot and compare three vectors. A missing file usually means the terminal is in a different folder. Use the file browser to locate the unpacked labs folder. Keep pilot.tsv beside 00_pilot.py. The standard-library labs are 00, 01, 02, 04, 06 and 09. Lab 02 also needs the WiC archive.

For the numerical labs create an isolated environment once. On macOS or Linux use the following from inside labs.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python 03_alignment.py
```

On Windows use the analogous commands.

```text
py -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe 03_alignment.py
```

Run the remaining numbered files by substituting the script name. The reference run used Python 3.14.7 and NumPy 2.5.5 on CPU. The requirements file permits compatible NumPy 2.x releases. For the closest replay use the reference versions. Record the actual version with your environment's python -m pip freeze. Core synthetic work uses no hosted model, accelerator or API. Download the readings and install NumPy before disconnected work. The optional model and published-data extensions have separate access requirements. The repository contains original teaching material, with external works linked at source.

**First rule for every run.** Write down what should happen, one way the test could be fooled and one outcome that would surprise you. Run an unmodified copy. Save raw output. Change one thing, repeat, then explain both runs. The answer book contains the original outputs. Compare floating-point examples to displayed precision or state a justified tolerance. A near-zero tie in an SVD or a changed solver may alter a particular basis. Compare the predicted quantity.

## Common vocabulary

| Term | Working meaning |
|---|---|
| Observation | One measured item, for example a vector recorded at word onset |
| Independent unit | The unit of replication for an inference, such as a person, lemma or generated bank |
| Feature | One measured coordinate or constructed predictor |
| Vector, matrix, tensor | An ordered list, a rectangular array and a multidimensional array in these labs |
| Latent state | A variable in a model that the chosen instrument cannot fully see |
| Embedding | A representation of an item by coordinates in a space |
| Geometry | Relations such as distance, angle and neighbourhood under a specified metric |
| Invariant | A quantity that stays fixed under a specified transformation |
| Equivariance | Transforming the input changes the output in a predictable corresponding way |
| Readout | A rule mapping an internal state to an observable choice or number |
| Attractor and basin | A state or set approached under a dynamic rule, and the set of initial states that approach it |
| Ablation | Removing or replacing one component to test its contribution |
| Null model | A controlled alternative that lacks the signal of interest |
| Calibration data | Target-side examples used to estimate an alignment before evaluation |
| Held-out | Excluded from fitting, tuning, normalisation and result-driven decisions |
| Onto and one-to-one | Every target has a preimage, and distinct inputs stay distinct, respectively |
| Stalk and section | A local space of choices, and a compatible assignment over a region |

## Lab sequence

### Lab 00 · Reading a labelled file

Open pilot.tsv as plain text. Its twelve rows are invented examples. A tab separates columns. The word family here identifies a scene, while lemma identifies a vocabulary group. The action is a possible response. It is a proposed annotation and should never be an input feature in an action-prediction task.

1. Inspect rows 01 and 03. Predict their same-sense label. Repeat with 01 and 02. Make all unordered pairs sharing a lemma.
2. Run 00_pilot.py. For four uses there are 4 × 3 / 2 = 6 unordered pairs. Identify why all six pairs cannot be treated as six independent observations.
3. Copy the folder. Duplicate row 01 and rerun. Repair the duplicate and change one held-out family name to a training family. Record which check catches each error.
4. Submit a group-count table and a paragraph on why annotator agreement cannot be estimated from one writer.

### Lab 01 · A concept through its neighbours

Read 01_first_steps.py from the bottom up. Predict which reference best matches (2,1). The dot product multiplies corresponding entries then adds them. The norm of (2,1) is √5. Its cosine to (1,1) is 3/√10 ≈ 0.949. Its cosine to (1,0) is 2/√5 ≈ 0.894. An anchor selected by closeness can differ from a literal word label.

Rotate (x,y) to (−y,x) for every vector and repeat. Rotate the cue alone. Add a duplicate anchor, then one zero vector. Record which changes preserve the relational profile and why. Submit a table with predicted and observed results and one test for mismatched dimensions.

### Lab 02 · A real lexical baseline

Use the authors' [WiC data and paper](https://pilehvar.github.io/wic/) page and save the [WiC v1.0 archive](https://pilehvar.github.io/wic/package/WiC_dataset.zip) as WiC_dataset.zip beside 02_wic.py. Keep the archive compressed. Run the following. The code reads only the supplied training partition. It checks the SHA-256 of the verified archive. If the authors replace the archive, compare the new README, schema, provenance and split counts before changing that check.

```sh
python3 02_wic.py WiC_dataset.zip
```

For each sentence remove the indexed target token, lowercase and form a set of tokens containing a letter. Compute Jaccard overlap = intersection size / union size. The code chooses the smallest maximising cutoff over 0.00, 0.01, …, 1.00 on four deterministic lemma buckets. The fifth bucket is held out. A score at least as large as the cutoff predicts same sense.

**Reference analysis.** The 5,428 training examples yielded 4,228 fitting rows and 1,200 held rows across 276 held lemmas. The fitted threshold was 0.01. Fitting BA was 0.5691 and held BA was 0.5923. The constant classifier scores 0.5000. This is a descriptive teaching baseline on a custom partition. It has no model activations. Shared function words can drive it. The released development and test labels are unused. [Pilehvar & Camacho-Collados · WiC](https://arxiv.org/abs/1808.09121)

**Exercise.** Calculate the two class recalls. Record how often either class occurs per lemma and whether identical context sentences cross the lemma split. Select a stricter split on development data. Compare a length-only classifier and a rule excluding common function words. Use a fresh evaluation partition for an original claim. Report the difference and its group bootstrap interval. Do not compare this custom score directly with a published leaderboard.

**Offline alternative.** Use the pairs from Lab 00. Compute overlaps with the target removed by hand. Choose the threshold on branch and bat, then apply it once to bank. Mark the result an authored toy demonstration. One held lemma cannot support a population conclusion.

### Lab 03 · Geometry versus accurate translation

The script uses 60 training and 30 new five-dimensional rows. For a known orthogonal map, fit the orthogonal matrix minimising squared paired distances. With the row convention AᵀB=UΣVᵀ, the minimiser is UVᵀ. The script's data have an origin-preserving generative map, so the solution deliberately omits a translation term. For an affine extension subtract each training mean, transform and add the target training mean back.

Before running, predict the sign of the change in test RMSE when fitting rows are shuffled. The wrong map still preserves every distance within the source test cloud. In the rotation case it can score 1.0 on the distance comparison while predicting the wrong coordinates. Implement a nearest-target identification score and a ridge fit. Make the last dimension invisible and reverse the mapping. Show two inputs that become indistinguishable. Deliver a 3 × 3 comparison and the collision.

### Lab 04 · A numerical artefact

For x′=−x and x(0)=1, Euler updates multiply x by 1−h. Over time five, h=2.5 gives (−1.5)²=2.25. The analytic solution is exp(−5)≈0.00674. The model decays while the numerical method oscillates and grows. Rerun at 0.5, 0.1 and 0.01. Graph absolute error on paper. For x↦tanh(gx) change the gain and perturb a zero initial state. Submit one counterexample to “stable in my simulation implies stable in the model”. Choose steps dividing the duration exactly.

### Lab 05 · Individuals and repeated observations

The generator draws one offset per simulated person, then 40 noisy trials per person. The naive bootstrap discards the dependency. Compare both intervals. For a two-person toy with differences (1,1,1) and (−1,−1,−1), resampling people gives means −1,0,1. Resampling six rows independently makes the extremes much rarer.

Vary the number of people while keeping total observations fixed. Repeat across 30 random seeds. Evaluate empirical coverage of the known generating mean 0.035. For a null experiment set that mean to zero and rerun. Discuss why a significant result on one seed would be uninformative. Return the coverage numerator and denominator, the independent unit and the permutation assumption.

### Lab 06 · Local inconsistency and energy

For a single pattern p=(−1,1,1), the three off-diagonal couplings are (−1/3,−1/3,+1/3). Their sign product is positive and p satisfies all of them. Adding the other two one-negative patterns makes all three couplings −1/3. Any two signs must agree somewhere among three binary values. Two satisfied edges and one unsatisfied edge give energy −1/3.

Run 06_spins.py. Reverse the update order. Implement simultaneous updates separately. For two mutually excitatory spins started at (+1,−1), simultaneous updates swap the signs on every step. Derive the single-flip identity ΔE = 2sᵢΣⱼJᵢⱼsⱼ for symmetric zero-diagonal J. State which update assumption fails in a two-cycle. Report trajectories and the role of ties.

### Lab 07 · Replicating the modern retrieval identity

Use 07_retrieval.py and [Krotov & Hopfield 2021 · Large associative memory](https://arxiv.org/html/2008.06996v3) §3.2. Its β-scaled energy is half the squared norm minus log-sum-exp of the scaled overlaps divided by β. For β=1, M=I and cue (ln 3,0), the weights are (0.75,0.25) and the retrieved point equals the weights. A quarter turn takes the output to (−0.25,0.75) if the cue and memories move together.

Compute this by hand, then reproduce in two and five dimensions. Record the maximum error over at least 20 independent banks. With float64, require the paired orthogonal identity to within 10⁻⁹ for well-scaled inputs. Include a non-orthogonal stretch and an independent value projection. Record exact and accidental matches. Sweep β with the memory scale fixed. Report both energy and target identity. The 12-step horizon by itself is not a convergence certificate.

### Lab 08 · The danger of history

In 08_history.py the learner observes a noisy present cue and, in some conditions, a prior. The target reverses when context switches. Predict which errors the history predictor will make. Report performance separately for repeats and switches. Reweight them 50/50. In the supplied run, history is better on average but worse on switches than the instantaneous predictor. The trace is a linear combination of history and current input. Differences from the history fit may arise from the ridge penalty.

Replace the old cue with a shuffled one and vary the switch probability. Compare the optimal rule when switch probability is zero versus one. Prepare a table of input availability and parameter counts. The additional state has no biological identification.

### Lab 09 · A hole that follows from arithmetic

For all triples of nonnegative weights adding to one, let A be the region where the first weight is at least t, with B and C defined similarly. Pairs intersect exactly when 2t≤1. Triples intersect exactly when 3t≤1. The triangles are closed convex sets. For this finite cover the nerve describes the topology of their union. On this small complex β₁ = β₀ − vertices + edges − faces because higher homology vanishes.

Draw the 60%, 45% and 30% cases. Compare with the independent signed-edge example. Change the triple intersection by removing the middle of the domain and identify which assumptions now require rechecking. Make a null example where uniform weights yield a different sampled complex. Submit the constructed space, its observations and the threshold assumptions separately.

### Lab 10 · Readout and intervention

In 10_transfer.py the latent mapping is a rotation, and the recipient reads one known direction. A unit move in the correctly mapped first direction changes the logit by one. A move along the second changes it by zero up to numerical error. Refit with shuffled pairs. Add a second readout, move along both directions and report the complete 2 × 2 effect matrix. Deliberately give two directions a shared effect. Test whether a high readout correlation still implies selective intervention.

### Lab 11 · When agreement is a bad score

Two domains use different maps. Compare a global fit, local fits and random domain assignments. Good local maps disagree if evaluated outside their own domains. The starter script computes this counterfactual disagreement on all test points. Actual agreement on an overlap requires a defined overlap and a shared target quantity.

Create a shared first coordinate in a 3D version, rotate only the other two and define the restriction as the shared first coordinate. Calculate the mean disagreement before and after restriction. Add a zero prediction and compare its predictive accuracy. Submit an example where a consistency penalty helps and one where it erases useful information.

### Lab 12 · Coupled state as a positive control

12_coupled_control.py is an original synthetic construction. Four latent domains each have six noisy input channels. During a delay, a synaptic-style trace feeds a pooled local state. An old association is correct on repeats and misleading after an unannounced switch. The readout receives a weak present cue. A direct history control sees the same initial observation. Scrambling group membership and replacing it with an equal-rank random projection test the hand-chosen grouping. The labels are used only to score.

With initial states zero, ρ=0.8 and λ=0.91, a unit pulse first contributes 0.2 to the trace. On the next update it contributes 0.09 × 0.2 = 0.018 to a unit-gain pooled channel. The code divides by that fixed scale at every delay. This makes the delay-one estimate equal to direct pooling. The assertion tests it. At delay eight, the fixed scaling can overemphasise the old association. This intentional failure is part of the lesson.

Run the five seeded banks. The default returns switch and repeat accuracy, not BA over target classes. Add calibrated gain fitted on separate simulated episodes, a generic learned recurrent comparator and a no-history baseline. Record which arm knows the locality prior. Test fixed versus matched gain, trace reset, partial observations and a new distribution of switch times. Report results by independent seed bank and delay. A gain here tests the utility of imposed structure. The published neuron–astrocyte model requires its own equation-level replication.

## Worked examination clinic

**A. What exactly is the map preserving?** A has rows (1,0),(0,1),(1,1). B has (0,1),(−1,0),(−1,1). The row map with rows (0,1),(−1,0) sends each A row to its B counterpart. It sends a held-out (2,1) to (−1,2). The within-space distances are √2,1,1 in both systems. A fixed readout that simply returns the first coordinate produces 2 in A and −1 in B. If the recipient reads its second coordinate instead, the answer is 2. Geometric preservation and readout preservation are distinct tests.

**B. Why a high score can mislead.** Of 80 positives, 72 are recovered. Of 20 negatives, 6 are correctly rejected. Accuracy is (72+6)/100=0.78. BA equals (72/80+6/20)/2=0.60. An always-positive classifier gets 0.80 accuracy and 0.50 BA. Specify the score before seeing outcomes. If several examples derive from one story, compute uncertainty over independent stories or the relevant sampling unit.

**C. A model with a missing variable.** Two trials have identical observed x=0. One has history a=1, the other a=−1. The target y is the sign of x+a. A deterministic function of x alone must make the same prediction on both. Under equal frequencies it gets at most one right. Adding a makes both solvable. A delayed copy of the cue might supply a as readily as a particular cell model. Compare both before assigning a mechanism.

**D. A global inconsistency.** On a loop require b=a, c=b and a=−c. Substitution gives a=−a. In real vectors this admits a=0. For spins restricted to ±1 it has no solution. Encoding a reversal as 1 and preservation as 0 over mod-two arithmetic, the sum around the loop is 1. Any set of vertex relabellings changes two incident bits at a time, preserving parity. This is a concrete obstruction on the graph. It does not entail a semantic conflict in a language model.

**E. Synthetic clock fallback for A06.** Take nine bins, stimulus u=(1,0,0,1,0,0,0,0,0), shift it two bins to form y and add a nuisance signal alternating ±0.1. A candidate response predicted at lag zero places both peaks incorrectly. At lag two the residual magnitude is 0.1 per bin, so RMSE is 0.1. Now let the training response include the tail of a test stimulus and identify which rows must be purged. This exercises the method with a known answer. It is not a reconstruction of participant data.

## Replication briefs

| Project | Starting evidence and scope | Minimum handover |
|---|---|---|
| Lexical benchmark | [WiC data and paper](https://pilehvar.github.io/wic/) training partition, independent reimplementation of the course baseline | Archive hash, token rule, group counts, thresholds, confusion matrix and a deliberately leaked split |
| Equation replication | [Krotov & Hopfield 2021 · Large associative memory](https://arxiv.org/html/2008.06996v3) §3.2 and [Ramsauer et al. · Modern Hopfield networks](https://arxiv.org/abs/2008.02217) | Derivation, analytic case, 20 float64 checks, one failure and a table by β |
| Figure reproduction | [Goldstein et al. · Word geometry](https://pmc.ncbi.nlm.nih.gov/articles/PMC10980748/) · [Goldstein · Figure source files](https://zenodo.org/records/10658831) · [Author analysis notebook](https://github.com/hassonlab/247-plotting/blob/main/scripts/tfspaper_zeroshot.ipynb) | One named public series, printed panel, checksums, three value checks and a note on unavailable upstream data |
| Coupled-memory replication | [Kozachkov, Slotine & Krotov · PNAS](https://pmc.ncbi.nlm.nih.gov/articles/PMC12130835/) and [Neuron–astrocyte code](https://github.com/kozleo/naam) | Match one documented simulation setting or label an algebra-only fallback. Include tensor cost, timing assumptions, code differences and failed attempts. |
| Geometry replication | [Moschella et al. · Relative representations](https://arxiv.org/abs/2209.15430) · [Kawakita et al. · Colour alignment](https://www.nature.com/articles/s41598-024-65604-1) | Rebuild the invariance argument, then match small clouds with ambiguous symmetries. Mark any self-created data as a method demonstration. |

## Copyable research forms

### Evidence card

- Full source, version, date, section and figure
- What was observed, simulated or derived
- Population, item, measurement, time scale and independent unit
- Strongest supported sentence and one tempting overclaim
- Alternative explanation and one discriminating observation
- Open inputs, restrictions, missing steps and proposed replication level

### Preregistration

- Study identifier, date, owner, question and closest prior work
- Primary contrast, metric, direction, minimum effect and uncertainty method
- Independent unit, pilot variance, sample plan, stopping point and exclusions
- Source hash, split algorithm, train-only transforms, calibration and holdout custodian
- Baselines, budget, search space, selection rule, null and positive control
- Action for material gain, small gain, uncertainty, failure or invalid controls
- Locked result shell and permitted exploratory analyses

### Data and run card

- Rights, permitted use, de-identification, access route and redistribution limits
- Row schema, units, exclusions, missingness, duplicate families and counts by split
- Versioned code, operating system, Python, dependencies, hardware and command
- Seed, timestamps, bytes, runtime, parameter and state counts
- Predictions or permitted aggregates, effect with interval, error strata, file digests
- Independent reviewer, replay date, deviations, failed runs and reproducibility decision

### Result shell

| Comparison | Holdout and n | Native result | Baseline | Proposed | Paired effect and interval | Negative control | Allowed claim |
|---|---|---|---|---|---|---|---|
| Primary | Fill before running | Report ceiling | Validation-selected | Locked method | Include units | Pass or fail with reason | Write after controls |
| Robustness | New family or time | Same readout | Same budget | Same settings | Sensitivity | Record deviations | Narrow if needed |

**Defence prompts.** Which transformation would leave your score unchanged while destroying the ability to use the representation? Where could future information enter? Which groups were actually independent? What does your best control explain? What would change your conclusion? What could another student reproduce tomorrow?
