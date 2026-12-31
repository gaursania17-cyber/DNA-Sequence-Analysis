#!/usr/bin/env python3
"""Normalize a standard NCBI BLAST Hit Table CSV into a labeled CSV."""
import csv
import sys

FIELDS = [
    "query_id", "subject_accession", "percent_identity", "alignment_length",
    "mismatches", "gap_opens", "query_start", "query_end",
    "subject_start", "subject_end", "evalue", "bit_score"
]

def main():
    if len(sys.argv) != 3:
        raise SystemExit(
            'Usage: python annotate_blast_csv.py "HitTable.csv" output.csv'
        )
    source, destination = sys.argv[1], sys.argv[2]
    with open(source, newline="", encoding="utf-8-sig") as inp:
        rows = list(csv.reader(inp))
    rows = [row for row in rows if row and any(cell.strip() for cell in row)]
    if not rows:
        raise SystemExit("Input CSV is empty.")
    # NCBI Hit Table CSV exports commonly contain 12 fields per result.
    # If the first row is a header, skip it.
    if len(rows[0]) == 12 and any("query" in c.lower() or "subject" in c.lower()
                                  for c in rows[0]):
        rows = rows[1:]
    valid = []
    for line_no, row in enumerate(rows, start=1):
        if len(row) != 12:
            continue
        valid.append(row)
    if not valid:
        raise SystemExit(
            "No 12-column BLAST rows found. Confirm that you selected "
            "'Hit Table (csv)' in NCBI BLAST."
        )
    with open(destination, "w", newline="", encoding="utf-8") as out:
        writer = csv.writer(out)
        writer.writerow(FIELDS)
        writer.writerows(valid)
    print(f"Wrote {len(valid)} BLAST hit rows to {destination}")

if __name__ == "__main__":
    main()
