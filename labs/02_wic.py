"""Published WiC v1.0 training split only. Supply the authors' ZIP as the argument."""
import hashlib
import re
import sys
from collections import Counter
from pathlib import Path
from zipfile import ZipFile


def words(sentence, index):
    tokens = sentence.casefold().split()
    if not 0 <= index < len(tokens):
        raise ValueError("Target outside sentence")
    return {t for i, t in enumerate(tokens) if i != index and re.search("[a-z]", t)}


def fold(lemma):
    digest = hashlib.sha256(lemma.casefold().encode()).hexdigest()
    return int(digest, 16) % 5


def load(path):
    fingerprint = hashlib.sha256(path.read_bytes()).hexdigest()
    print("sha256", fingerprint)
    if fingerprint != "f1a2fb67d903c5b9b1180f1035d4228f7c0254e8f5f868d556235457046bd4b2":
        raise ValueError("Unrecognised archive. Verify the source and version before changing the hash.")
    with ZipFile(path) as z:
        data = z.read("train/train.data.txt").decode().splitlines()
        labels = z.read("train/train.gold.txt").decode().splitlines()
    rows = []
    for row, label in zip(data, labels, strict=True):
        lemma, pos, indices, left, right = row.split("\t")
        i, j = map(int, indices.split("-"))
        a, b = words(left, i), words(right, j)
        similarity = len(a & b) / max(1, len(a | b))
        assert label in {"T", "F"}
        rows.append((lemma.casefold(), similarity, label == "T"))
    return rows


def balanced(rows, threshold):
    cells = Counter((label, score >= threshold) for _, score, label in rows)
    recalls = [cells[y, y] / (cells[y, True] + cells[y, False]) for y in [True, False]]
    return sum(recalls) / 2


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python 02_wic.py WiC_dataset.zip")
    rows = load(Path(sys.argv[1]))
    fit = [r for r in rows if fold(r[0]) != 0]
    hold = [r for r in rows if fold(r[0]) == 0]
    assert {r[0] for r in fit}.isdisjoint({r[0] for r in hold})
    cut = max([i / 100 for i in range(101)], key=lambda t: balanced(fit, t))
    print("rows, fit, held", len(rows), len(fit), len(hold))
    print("held lemmas", len({r[0] for r in hold}), "positives", sum(r[2] for r in hold))
    print("cutoff", cut, "fit BA", round(balanced(fit, cut), 4),
          "held BA", round(balanced(hold, cut), 4))
    print("constant BA", balanced(hold, 0))
