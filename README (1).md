# Public FASTA Sequence Analyzer

A simple, zero-dependency Python script to read public biological sequence files (FASTA format) programmatically and report their basic properties.

## Features
- **Zero External Dependencies**: Programmed entirely in standard Python without needing packages like `Biopython`.
- **Stream Processing**: Uses Python generators to read files line-by-line, keeping memory usage minimal regardless of file size.
- **Comprehensive Analytics**: Calculates and reports:
  - Sequence Length (in base pairs)
  - GC Content (%)
  - Individual Nucleotide Composition (A, T, G, C counts, case-insensitively)
- **Standard Format Ready**: Designed to dynamically parse and analyze any standard FASTA (`.fna` or `.fasta`) file.

## Getting Started

### Prerequisites
- Python 3.x

### How to Run
1. Clone the repository:
   ```bash
   git clone <your-repo-link>
   cd <your-repo-name>
   ```
2. Run the script directly:
   ```bash
   python fasta_analyzer.py
   ```
