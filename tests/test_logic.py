import unittest

from logic import add_expense, list_expenses, summary


class LogicTests(unittest.TestCase):
    def test_add_expense(self):
        expenses = []
        exp = add_expense(expenses, 5.0, 'food', '', '2026-05-18')
        self.assertEqual(exp['id'], 1)
        self.assertEqual(exp['amount'], 5.0)
        self.assertEqual(len(expenses), 1)

    def test_summary_and_by_cat(self):
        expenses = [
            {'amount': 10, 'category': 'a'},
            {'amount': 2.5, 'category': 'b'},
            {'amount': 3.5, 'category': 'a'},
        ]
        total, by_cat = summary(expenses)
        self.assertAlmostEqual(total, 16.0)
        self.assertAlmostEqual(by_cat['a'], 13.5)
        self.assertAlmostEqual(by_cat['b'], 2.5)

    def test_list_filter(self):
        expenses = [
            {'id': 1, 'amount': 1, 'category': 'x'},
            {'id': 2, 'amount': 2, 'category': 'y'},
        ]
        self.assertEqual(len(list_expenses(expenses, 'x')), 1)
        self.assertEqual(len(list_expenses(expenses, None)), 2)


if __name__ == '__main__':
    unittest.main()
