import json
import os
from typing import List, Dict

DB_FILE = os.path.join(os.path.dirname(__file__), 'expenses.json')


class CorruptedDataError(Exception):
    """Raised when the expenses file exists but cannot be parsed as valid JSON/list."""


def load_expenses() -> List[Dict]:
    """Load expenses from JSON file.

    - Returns an empty list if the file does not exist.
    - Raises CorruptedDataError if file contents are not valid JSON or not a list.
    """
    if not os.path.exists(DB_FILE):
        return []
    try:
        with open(DB_FILE, 'r', encoding='utf-8') as f:
            data = json.load(f)
        if not isinstance(data, list):
            raise CorruptedDataError('Expenses file has unexpected structure')
        return data
    except json.JSONDecodeError as e:
        raise CorruptedDataError('Expenses file is corrupted (invalid JSON)') from e


def save_expenses(expenses: List[Dict]) -> None:
    dirpath = os.path.dirname(DB_FILE)
    if dirpath and not os.path.exists(dirpath):
        os.makedirs(dirpath, exist_ok=True)
    tmp = DB_FILE + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(expenses, f, ensure_ascii=False, indent=2)
    os.replace(tmp, DB_FILE)
