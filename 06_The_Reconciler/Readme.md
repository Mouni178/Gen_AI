# Problem A – The Reconciler

## Overview
The Reconciler is a Python-based company record matching system designed to identify the same companies across two datasets, even when their names are written differently.

For example:
- Reliance Industries Ltd
- Reliance Industries Limited

Although the names are different, they refer to the same company.

## Problem Statement
The objective is to match company records from two files while handling variations in company names, abbreviations, punctuation, and formatting.

## Approach

The solution uses multiple matching techniques to identify potential matches.

1. **Data Preprocessing:** Clean and normalize company names.
2. **Name Normalization:** Handle differences in capitalization, punctuation, and common company suffixes.
3. **Exact Matching:** Identify records with identical normalized names.
4. **Candidate Generation:** Use blocking techniques to reduce unnecessary comparisons.
5. **Record Matching:** Compare candidate records using matching signals.
6. **Evaluation:** Measure matching performance using available ground-truth pairs.

## Technologies Used
- Python
- Pandas
- Data Processing
- Record Linkage
- String Matching

## Project Structure

```text
Problem-A/
├── src/
│   ├── preprocessing scripts
│   ├── matching scripts
│   └── analysis scripts
├── data/
├── README.md
└── requirements.txt
```

## Key Learning Outcomes
- Working with real-world company datasets.
- Handling inconsistent company names.
- Implementing record linkage techniques.
- Reducing computational complexity through candidate blocking.
- Evaluating matching accuracy and recall.

## Conclusion

This project demonstrates an approach to reconciling company records across two datasets using data preprocessing, candidate generation, and matching techniques.
