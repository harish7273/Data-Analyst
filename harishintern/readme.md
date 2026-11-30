```markdown
# Netflix Dataset: Data Cleaning & Preparation

## Dataset
Raw dataset: `netflix_titles.csv` (Netflix Movies and TV Shows).

## Cleaning Steps Performed
1. Identified and removed exact duplicate entries.
2. Filled missing `director`, `cast`, and `country` values with `Unknown`, and missing `rating` values with `Not Rated`. Removed rows missing `date_added` or `duration`.
3. Stripped leading and trailing whitespace from all text columns.
4. Standardized `date_added` to ISO format (`YYYY-MM-DD`) and converted `release_year` to an integer.

## Files Included
- `harish_intern.py` — Python data cleaning script
- `cleaned_netflix.csv` — Final cleaned dataset
```
