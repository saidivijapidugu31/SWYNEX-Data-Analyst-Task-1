# Workflow

1. Load the supplied CSV without modifying the source.
2. Count original rows and inspect duplicate order IDs / exact duplicate rows.
3. Remove exact full-row duplicates, keeping the first copy.
4. Parse dates strictly; quarantine invalid dates.
5. Quarantine rows with missing `unit_price`.
6. Trim and standardize region/category labels.
7. Calculate `line_total`; returned records have a total of zero.
8. Save accepted rows, quarantined rows, quality log and validation results.
9. Reconcile accepted + quarantined rows to the post-deduplication row count.
