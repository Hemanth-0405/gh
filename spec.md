# Spec: Expense Tracker CLI

Features:
- Add expense: `amount`, `category`, optional `description`. Auto-date today.
- Summary: total spending + breakdown by category.
- List: table format, optional `--category` filter.
- Store in `expenses.json` in project root.
- Validate positive amounts and non-empty category at CLI boundary.
- Handle missing file (auto-create) and corrupted file (error and exit).
