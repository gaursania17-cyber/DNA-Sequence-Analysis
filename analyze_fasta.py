#!/usr/bin/env python3
"""Parse a FASTA file and report nucleotide composition and GC content."""
from collections import Counter
from pathlib import Path
import sys

VALID = set("ACGTN")

def read_fasta(path):
    records = []
    name = None
    chunks = []
    with open(path, encoding="utf-8") as handle:
        for raw in handle:
            line = raw.strip()
            if not line:
                continue
            if line.startswith(">"):
                if name is not None:
                    records.append((name, "".join(chunks).upper()))
                name = line[1:].strip() or f"sequence_{len(records)+1}"
                chunks = []
            else:
                if name is None:
                    raise ValueError("FASTA sequence data found before a >header line.")
                chunks.append("".join(line.split()))
    if name is not None:
        records.append((name, "".join(chunks).upper()))
    if not records:
        raise ValueError("No FASTA records found.")
    return records

def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python analyze_fasta.py input.fasta")
    for name, seq in read_fasta(sys.argv[1]):
        if not seq:
            raise ValueError(f"{name}: empty sequence")
        invalid = sorted(set(seq) - VALID)
        if invalid:
            raise ValueError(f"{name}: unsupported symbols: {', '.join(invalid)}")
        counts = Counter(seq)
        length = len(seq)
        gc = (counts["G"] + counts["C"]) / length * 100
        print(f"Sequence: {name}")
        print(f"Length: {length} nt")
        for base in "ACGTN":
            print(f"{base}: {counts[base]} ({counts[base]/length*100:.2f}%)")
        print(f"GC content: {gc:.2f}%")
        print()

if __name__ == "__main__":
    main()
