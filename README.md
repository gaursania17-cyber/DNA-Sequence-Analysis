# Task 02 – Database Search and Annotation

## Aim
Search a public nucleotide database with a DNA query sequence, record the search parameters, interpret the database hits, and provide an annotation table of selected matches.

## Query sequence
The query used was `Sample_DNA_Sequence`:

```fasta
>Sample_DNA_Sequence
AAAAATTTTGGGGCCCC
```

Length: 17 nucleotides.

## Database search
The sequence was submitted to NCBI Nucleotide BLAST against the Core nucleotide database (`core_nt`). The selected program was BLASTN with the "Somewhat similar sequences" option. The recorded settings are in [`search_parameters.md`](search_parameters.md).

NCBI assigned request ID `KC1VSMEW014`. The results page reported that parameters were adjusted for a short input sequence.

## Results and interpretation
The results page displayed multiple database hits, including records from *Fragaria vesca*, *Actinidia eriantha*, *Pararge aegeria*, and *Ipomoea triloba*. Several visible hits showed 100% query coverage and 100% identity for the 17-nt query.

These matches must be interpreted cautiously. A perfect match across only 17 nucleotides is a short local match and is not sufficient to establish the organism of origin, gene identity, or biological function. The appearance of records from different organisms reinforces that this query has low discriminatory power.

A selected set of visible hits is documented in [`annotation_table.csv`](annotation_table.csv). The table preserves only values that could be read from the supplied BLAST screenshots. It does not infer unreadable E-values or other missing fields.

## Files
- `sample_sequence.fasta` – query sequence in FASTA format.
- `search_parameters.md` – recorded NCBI search settings and RID.
- `annotation_table.csv` – selected hit annotations from the visible NCBI results.
- `analyze_fasta.py` – script to parse a FASTA file and report sequence length, nucleotide composition, and GC content.
- `annotate_blast_csv.py` – script to read a downloaded NCBI Hit Table CSV and produce a normalized annotation CSV.

## How to run
Requires Python 3.8 or later. No third-party packages are required.

```bash
python analyze_fasta.py sample_sequence.fasta
```

To process the downloaded NCBI Hit Table CSV:

```bash
python annotate_blast_csv.py "HitTable.csv" normalized_blast_hits.csv
```

The downloaded NCBI CSV should be the original **Hit Table (csv)** export. The script accepts the standard 12-column BLAST tabular layout (with or without a header row).

## Reproducibility and limitations
The NCBI result is time-sensitive because public databases change. The RID is recorded so the original search can be referenced while it remains available. The screenshots and downloaded hit table should be retained as evidence of the search. The annotation table is a selected summary, not a substitute for the full downloaded result file.
