# Memory and Meaning

**Can a translation between two brains or models preserve the distinctions that give a concept its meaning?**

Consider the word *bank*. A cue about ducks should favour a riverbank. A cue about a mortgage should favour a financial institution. Two systems might make both distinctions while encoding them in completely different coordinates. How would we test whether a map learned on other words carries that distinction into a new context?

This repository contains a [research programme](research/programme.md), a course for independent study and 13 Python labs. It connects Saussure’s account of linguistic value with associative memory, representational geometry and neural dynamics. The studies are proposals. The labs illustrate tests and failure modes using synthetic examples and one published lexical benchmark.

## [Resource library](resources/README.md)

Browse papers, lectures, books, worked examples, data and code in one place. Follow a week code back to its lesson. The offline reader can search by title, author or week. The [catalogue](resources/catalog.jsonld) and [ordered reading lists](resources/reading-lists.jsonld) are available as JSON-LD.

## Start here

- **Explore the idea.** [Download the ZIP](https://github.com/bananawalnut/memory-and-meaning/archive/refs/heads/main.zip), unpack it and open `reader/index.html` locally. Choose **Four experiments** to rotate a memory space, reshape a convex hull, change the overlap of three memories or flip a spin. The reader works offline. Linked papers and datasets require a connection.
- **Study the research question.** The [programme](research/programme.md) lays out six studies and the evidence each would require. Start with the two senses of *bank*, then examine what changes when the receiving system has to act on a translated state.
- **Take the course.** Begin with the [placement check and worked lesson](course/start-here.md). The standard route takes 108 teaching weeks, with an optional eight-week mathematics bridge.

| Stage | Material |
| --- | --- |
| Bridge and weeks 1–84 | [Common core](course/common-core.md) covering language, mathematics, programming, statistics, neural computation, geometry and topology |
| Weeks 85–96 | [Choose one studio](course/studios-and-capstone.md) in meaning and human recordings, model interventions, geometry and transport, or neuron–astrocyte models |
| Weeks 97–108 | [Capstone](course/studios-and-capstone.md#capstone--weeks-97108) with an original question, controls, paper, defence and replay |
| While studying | [Illustrations](course/illustrations.md) · [Practical guide](course/practical-guide.md) · [Answer book and reference runs](course/answer-book.md) |

## Run a first experiment

From the repository root with Python 3.11 or later, run the first lab using only the standard library.

```sh
python3 labs/00_pilot.py
```

It holds out the word *bank* and checks that the training and test examples share no lemmas or sentence families. For a numerical experiment, use the following commands on macOS or Linux.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r labs/requirements.txt
.venv/bin/python labs/03_alignment.py
```

Compare the paired and shuffled rows for a rotation. The distance correlations agree even as the prediction errors diverge. The [guide](course/practical-guide.md) covers Windows, interpretation and the separate WiC download required by Lab 02. The [labs directory](labs/) includes the synthetic pilot data. External datasets remain with their publishers.

## Edit and rebuild the reader

The [catalogue](resources/catalog.jsonld), the Markdown in `research/` and `course/`, the scripts in `labs/`, the interactive fragments in `figures/` and the reader code in `tools/` are the source files. After editing them, use the virtual environment above.

```sh
.venv/bin/python -m pip install -r tools/requirements.txt
.venv/bin/python tools/build_reader.py
.venv/bin/python tools/build_reader.py --check
```

The build matches lessons to their answers, embeds lab code and figures and checks the internal links. Commit the regenerated library, reading lists and `reader/index.html` alongside the sources. See [maintaining the library](tools/README.md). Keep downloaded datasets, personal notes and unpublished participant material outside the repository.
