# NCBI BLAST search parameters

## Query
- Query ID/title: `Sample_DNA_Sequence`
- Sequence: `AAAAATTTTGGGGCCCC`
- Query length: 17 nucleotides
- Molecule type: nucleotide

## Search settings recorded from the NCBI BLAST screenshots
- Website/tool: NCBI Web BLAST, Nucleotide BLAST
- Program: BLASTN (`blastn`)
- Database: Core nucleotide database (`core_nt`)
- Program selection: Somewhat similar sequences (`blastn`)
- Word size: 7
- Short-query adjustment: enabled ("Automatically adjust parameters for short input sequences")
- Expect threshold: 0.05
- Maximum target sequences: 100
- Match/mismatch scores: 2, -3
- Gap costs: existence 5, extension 2
- Low-complexity filter: unchecked
- Mask for lookup table only: checked
- Search request ID (RID): `KC1VSMEW014`
- Search date shown by NCBI: 31 December 2026

NCBI displayed the message: "Your search parameters were adjusted to search for a short input sequence."

## Notes
The query is only 17 nt long. Short exact matches can occur by chance in many unrelated database records. Therefore, a 100% identity match over this query length is not sufficient to identify an organism, gene, or biological function. Interpret matches cautiously.
