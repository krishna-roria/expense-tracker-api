"""Expense Tracker API: small expense manager with JSON storage."""
import json, os
from datetime import date

DB = os.path.join(os.path.dirname(__file__), 'expenses.json')

def _load():
    return json.load(open(DB)) if os.path.exists(DB) else []

def _save(data):
    json.dump(data, open(DB, 'w'), indent=2)

def add_expense(amount, category, note=''):
    data = _load()
    data.append({'amount': amount, 'category': category, 'note': note, 'date': str(date.today())})
    _save(data); return data[-1]

def list_expenses(category=None):
    data = _load()
    return [e for e in data if category is None or e['category'] == category]

def monthly_summary(month):
    total, by_cat = 0, {}
    for e in _load():
        if e['date'].startswith(month):
            total += e['amount']; by_cat[e['category']] = by_cat.get(e['category'], 0) + e['amount']
    return {'month': month, 'total': total, 'by_category': by_cat}

if __name__ == '__main__':
    add_expense(250, 'food', 'lunch'); add_expense(500, 'travel', 'metro card')
    print(monthly_summary(str(date.today())[:7]))
