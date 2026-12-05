# SWYNEX – Clean Transaction Records

## Project
Retail Profitability (simulated) – Task 1: Clean transaction records.

## Run
Requires Python 3 and pandas. The supplied input and generated output are included. To reproduce:
```bash
python -m pip install pandas openpyxl
python clean_transactions.py
```

## Files
- `input/retail-sales-raw.csv`: unchanged supplied source.
- `input/data-dictionary.csv`: field definitions from the supplied workbook.
- `input/validation-template.csv`: supplied validation template.
- `output/retail-sales-clean.csv`: accepted cleaned records with `line_total`.
- `output/quarantined-records.csv`: rows excluded from clean output, with reasons.
- `output/quality-log.csv`: counts and notes.
- `output/validation-results.csv`: three validation cases.
- `documentation/assumptions-and-decisions.md`: cleaning choices and limitations.

## Important
This is fictional practice data only. No real customer records or production systems were used. Review the outputs before submission; do not claim a validation passed unless the evidence is visible and verified.
