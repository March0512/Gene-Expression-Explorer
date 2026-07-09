# Gene Expression Explorer

A Python project for parsing, preprocessing, and exploring Gene Expression Omnibus (GEO) SOFT datasets.

> **Status:** 🚧 Under active development

## About

This project is being developed as a learning journey in scientific Python and bioinformatics.

Rather than relying on high-level libraries from the beginning, the project starts by implementing core functionality using Python's standard library and gradually introduces tools such as NumPy, Pandas, and Matplotlib as the project evolves.

## Current Features

- Parse GEO SOFT files
- Extract gene expression tables
- Extract sample metadata
- Export data to CSV
- Basic preprocessing pipeline
- Sample dataset included for testing

## Repository Structure

```text
gene-expression-explorer/
├── assets/
│   ├── sample.csv
│   ├── GDS5206.soft
│   └── logic-algorithm.md
├── main.py
├── preprocessing.py
├── README.md
├── LICENSE
└── .gitignore
```

## Roadmap

- [x] SOFT file parser
- [x] Metadata extraction
- [x] CSV export
- [x] Basic preprocessing
- [ ] NumPy integration
- [ ] Pandas data structures
- [ ] Data visualization
- [ ] Exploratory data analysis
- [ ] Statistical analysis utilities

## Learning Goals

This project is intended to strengthen understanding of:

- Scientific Python
- Bioinformatics data processing
- Software design
- Version control with Git
- Reproducible research workflows

## License

Released under the MIT License.