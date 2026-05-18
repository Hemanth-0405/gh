from typing import List, Dict, Optional, Tuple


def add_expense(expenses: List[Dict], amount: float, category: str, description: str, date: str) -> Dict:
    next_id = 1
    if expenses:
        try:
            next_id = max(int(e.get('id', 0)) for e in expenses) + 1
        except Exception:
            next_id = len(expenses) + 1
    expense = {
        'id': next_id,
        'amount': float(amount),
        'category': category,
        'description': description or '',
        'date': date,
    }
    expenses.append(expense)
    return expense


def list_expenses(expenses: List[Dict], category: Optional[str] = None) -> List[Dict]:
    if category:
        return [e for e in expenses if e.get('category') == category]
    return list(expenses)


def summary(expenses: List[Dict]) -> Tuple[float, Dict[str, float]]:
    total = 0.0
    by_cat: Dict[str, float] = {}
    for e in expenses:
        amt = float(e.get('amount', 0))
        total += amt
        cat = e.get('category') or 'uncategorized'
        by_cat[cat] = by_cat.get(cat, 0.0) + amt
    return total, by_cat
