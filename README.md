# Expense Tracker CLI

Usage examples:

Add an expense:

```bash
python main.py add --amount 50 --category food --description "lunch"
```

List all expenses:

```bash
python main.py list
python main.py list --category food
```

Summary:

```bash
python main.py summary
```

Manual tests:

```bash
# Storage layer quick test
python -c "from storage import load_expenses, save_expenses; save_expenses([{'id':1,'amount':10,'category':'test','date':'2026-05-04','description':''}]); print(load_expenses())"

# Add and verify
python main.py add --amount 3.50 --category transport
python main.py summary
```
