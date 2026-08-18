# AI-Powered Data Cleaning Assistant

Profiles a messy retail sales dataset, uses the Gemini API to generate 
column-specific cleaning recommendations, applies those fixes with pandas, 
and verifies the results with a before/after comparison.

## Dataset
Retail Store Sales — Dirty for Data Cleaning (Kaggle), 12,575 transaction rows.

## Approach
1. **Profile** the raw data: missing values, dtypes, duplicate rows, and a 
   cross-column consistency check (Total Spent = Price × Quantity).
2. **Prompt** an LLM (Gemini) with the structured profile, asking for specific, 
   column-level cleaning steps — not vague advice.
3. **Apply** the suggested fixes with pandas, in dependency order:
   - Discount Applied: missing treated as "no discount" (False)
   - Price Per Unit / Quantity: recomputed from Total Spent where possible, 
     with category-level median/mode as fallback
   - Total Spent: recomputed from Price × Quantity once both are clean
   - Item: filled with "Unknown" for unresolved rows
4. **Verify**: re-profiled the cleaned data to confirm 0 missing values 
   across all 11 columns.

## Results
| Column | Missing (before) | Missing (after) |
|---|---|---|
| Item | 1,213 | 0 |
| Price Per Unit | 609 | 0 |
| Quantity | 604 | 0 |
| Total Spent | 604 | 0 |
| Discount Applied | 4,199 | 0 |

## Design notes
- The AI proposes fixes; it never touches the data directly — all fixes 
  are applied through reviewed, explicit pandas code.
- Recomputation from related columns was prioritized over statistical 
  imputation wherever the data allowed it.

## Tools
Python, Pandas, Google Gemini API