import argparse
import sys
from datetime import date

from storage import load_expenses, save_expenses, CorruptedDataError
from logic import add_expense, list_expenses, summary


def parse_args():
    parser = argparse.ArgumentParser(description='Expense Tracker CLI')
    sub = parser.add_subparsers(dest='cmd', required=True)

    p_add = sub.add_parser('add', help='Add an expense')
    p_add.add_argument('--amount', type=float, required=True)
    p_add.add_argument('--category', type=str, required=True)
    p_add.add_argument('--description', type=str, default='')

    p_list = sub.add_parser('list', help='List expenses')
    p_list.add_argument('--category', type=str, default=None)

    p_sum = sub.add_parser('summary', help='Show summary')

    return parser.parse_args()


def main():
    args = parse_args()
    try:
        expenses = load_expenses()
    except CorruptedDataError as e:
        print('Error: expenses file is corrupted. Please restore or delete expenses.json and try again.', file=sys.stderr)
        sys.exit(3)
    except Exception as e:
        print('Error reading expenses:', e, file=sys.stderr)
        sys.exit(1)

    if args.cmd == 'add':
        if args.amount <= 0:
            print('Amount must be positive', file=sys.stderr)
            sys.exit(2)
        if not args.category.strip():
            print('Category must be non-empty', file=sys.stderr)
            sys.exit(2)
        today = date.today().isoformat()
        exp = add_expense(expenses, args.amount, args.category.strip(), args.description, today)
        save_expenses(expenses)
        print(f"Added expense id={exp['id']} amount={exp['amount']} category={exp['category']}")

    elif args.cmd == 'list':
        items = list_expenses(expenses, args.category)
        if not items:
            print('No expenses')
            return
        print(f"{'ID':>3}  {'DATE':10}  {'AMOUNT':>8}  {'CATEGORY':12}  DESCRIPTION")
        for e in items:
            print(f"{e.get('id', ''):>3}  {e.get('date',''):10}  {float(e.get('amount',0)):8.2f}  {e.get('category','')[:12]:12}  {e.get('description','')}")

    elif args.cmd == 'summary':
        total, by_cat = summary(expenses)
        print(f'Total: {total:.2f}')
        for cat, amt in by_cat.items():
            print(f"- {cat}: {amt:.2f}")


if __name__ == '__main__':
    main()
