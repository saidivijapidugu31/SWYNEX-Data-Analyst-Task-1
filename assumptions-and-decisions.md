# Assumptions and decisions

1. The original `retail-sales-raw.csv` is preserved unchanged.
2. Exact duplicate full rows are removed, keeping the first occurrence. No rows are removed only because amounts match.
3. Dates are parsed strictly as `YYYY-MM-DD`. Unparseable dates are quarantined rather than guessed.
4. Rows with missing `unit_price` are quarantined; no price is imputed.
5. `region` and `category` are trimmed and converted to title case.
6. `line_total` is calculated as `quantity × unit_price` for non-returned records. For returned records, `line_total` is set to 0 while the original row and returned flag remain for audit.
7. Rows with invalid dates and/or missing prices are excluded from the clean CSV and retained in a separate quarantine file with reasons.
8. The task asks to inspect duplicate order IDs. In this supplied dataset, the repeated IDs are exact repeated rows; if non-identical rows share an ID in another dataset, they should be reviewed rather than automatically deleted.

## Limitations
- No missing prices or invalid dates are guessed or repaired.
- This is a simulated dataset, not a real retail business dataset.
- The cleaning rules should be confirmed with a data owner before use on real business data.
