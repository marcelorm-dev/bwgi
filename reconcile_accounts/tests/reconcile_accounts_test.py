import unittest
from src.reconcile_accounts import (
    reconcile_accounts,
    calculate_date,
    get_transaction,
)


class ReconcileAccountsUnitTest(unittest.TestCase):

    def test_calculate_date(self):
        self.assertEqual(calculate_date("2026-10-10", 10), "2026-10-20")
        self.assertEqual(calculate_date("2026-02-25", 15), "2026-03-12")

    def test_get_index_of_transaction_in_list(self):
        txs = [
            ["2020-12-03", "Tecnologia", "16.00", "Bitbucket"],
            ["2020-12-04", "Tecnologia", "16.00", "Bitbucket"],
        ]

        values = [
            [["2020-12-01", "Tecnologia", "16.00", "Bitbucket"], None],
            [["2020-12-02", "Tecnologia", "16.00", "Bitbucket"], txs[0]],
            [["2020-12-03", "Tecnologia", "16.00", "Bitbucket"], txs[0]],
            [["2020-12-04", "Tecnologia", "16.00", "Bitbucket"], txs[0]],
            [["2020-12-05", "Tecnologia", "16.00", "Bitbucket"], txs[1]],
            [["2020-12-06", "Tecnologia", "16.00", "Bitbucket"], None],
        ]

        for value, tx in values:
            self.assertEqual(get_transaction(value, txs), tx)

    def test_reconcile_accounts_happy_path(self):
        txs1 = [
            ["2020-12-04", "Tecnologia", "16.00", "Bitbucket"],
            ["2020-12-04", "Jurídico", "60.00", "LinkSquares"],
            ["2020-12-05", "Tecnologia", "50.00", "AWS"],
        ]

        txs2 = [
            ["2020-12-04", "Tecnologia", "16.00", "Bitbucket"],
            ["2020-12-05", "Tecnologia", "49.99", "AWS"],
            ["2020-12-04", "Jurídico", "60.00", "LinkSquares"],
        ]

        out1, out2 = reconcile_accounts(txs1, txs2)

        self.assertEqual(
            out1,
            [
                ["2020-12-04", "Tecnologia", "16.00", "Bitbucket", "FOUND"],
                ["2020-12-04", "Jurídico", "60.00", "LinkSquares", "FOUND"],
                ["2020-12-05", "Tecnologia", "50.00", "AWS", "MISSING"],
            ],
        )

        self.assertEqual(
            out2,
            [
                ["2020-12-04", "Tecnologia", "16.00", "Bitbucket", "FOUND"],
                ["2020-12-05", "Tecnologia", "49.99", "AWS", "MISSING"],
                ["2020-12-04", "Jurídico", "60.00", "LinkSquares", "FOUND"],
            ],
        )

    def test_reconcile_accounts_with_duplicated_transactions(self):
        txs1 = [
            ["2020-12-04", "Tecnologia", "16.00", "Bitbucket"],
            ["2020-12-04", "Tecnologia", "16.00", "Bitbucket"],
            ["2020-12-04", "Jurídico", "60.00", "LinkSquares"],
            ["2020-12-05", "Tecnologia", "50.00", "AWS"],
        ]

        txs2 = [
            ["2020-12-04", "Tecnologia", "16.00", "Bitbucket"],
            ["2020-12-05", "Tecnologia", "49.99", "AWS"],
            ["2020-12-04", "Jurídico", "60.00", "LinkSquares"],
            ["2020-12-04", "Jurídico", "60.00", "LinkSquares"],
        ]

        out1, out2 = reconcile_accounts(txs1, txs2)

        self.assertEqual(
            out1,
            [
                ["2020-12-04", "Tecnologia", "16.00", "Bitbucket", "FOUND"],
                ["2020-12-04", "Tecnologia", "16.00", "Bitbucket", "MISSING"],
                ["2020-12-04", "Jurídico", "60.00", "LinkSquares", "FOUND"],
                ["2020-12-05", "Tecnologia", "50.00", "AWS", "MISSING"],
            ],
        )

        self.assertEqual(
            out2,
            [
                ["2020-12-04", "Tecnologia", "16.00", "Bitbucket", "FOUND"],
                ["2020-12-05", "Tecnologia", "49.99", "AWS", "MISSING"],
                ["2020-12-04", "Jurídico", "60.00", "LinkSquares", "FOUND"],
                ["2020-12-04", "Jurídico", "60.00", "LinkSquares", "MISSING"],
            ],
        )

    def test_reconcile_accounts_with_duplicated_transactions_different_days(self):
        txs1 = [
            ["2020-12-02", "Tecnologia", "16.00", "Bitbucket"],
            ["2020-12-03", "Tecnologia", "16.00", "Bitbucket"],
            ["2020-12-04", "Tecnologia", "16.00", "Bitbucket"],
            ["2020-12-05", "Tecnologia", "16.00", "Bitbucket"],
            ["2020-12-06", "Tecnologia", "16.00", "Bitbucket"],
        ]

        txs2 = [
            ["2020-12-04", "Tecnologia", "16.00", "Bitbucket"],
            ["2020-12-04", "Tecnologia", "16.00", "Bitbucket"],
            ["2020-12-04", "Tecnologia", "16.00", "Bitbucket"],
            ["2020-12-04", "Tecnologia", "16.00", "Bitbucket"],
            ["2020-12-04", "Tecnologia", "16.00", "Bitbucket"],
            ["2020-12-04", "Tecnologia", "16.00", "Bitbucket"],
        ]

        out1, out2 = reconcile_accounts(txs1, txs2)

        self.assertEqual(
            out1,
            [
                ["2020-12-02", "Tecnologia", "16.00", "Bitbucket", "MISSING"],
                ["2020-12-03", "Tecnologia", "16.00", "Bitbucket", "FOUND"],
                ["2020-12-04", "Tecnologia", "16.00", "Bitbucket", "FOUND"],
                ["2020-12-05", "Tecnologia", "16.00", "Bitbucket", "FOUND"],
                ["2020-12-06", "Tecnologia", "16.00", "Bitbucket", "MISSING"],
            ],
        )

        self.assertEqual(
            out2,
            [
                ["2020-12-04", "Tecnologia", "16.00", "Bitbucket", "FOUND"],
                ["2020-12-04", "Tecnologia", "16.00", "Bitbucket", "FOUND"],
                ["2020-12-04", "Tecnologia", "16.00", "Bitbucket", "FOUND"],
                ["2020-12-04", "Tecnologia", "16.00", "Bitbucket", "MISSING"],
                ["2020-12-04", "Tecnologia", "16.00", "Bitbucket", "MISSING"],
                ["2020-12-04", "Tecnologia", "16.00", "Bitbucket", "MISSING"],
            ],
        )

    def test_reconcile_accounts_all_transactions_are_missing(self):
        txs1 = [
            ["2020-12-04", "Tecnologia", "16.00", "Bitbucket"],
            ["2020-12-04", "Jurídico", "60.00", "LinkSquares"],
            ["2020-12-05", "Tecnologia", "50.00", "AWS"],
        ]

        txs2 = [
            ["2020-12-05", "Tecnologia", "49.99", "AWS"],
            ["2020-12-10", "Jurídico", "60.00", "LinkSquares"],
            ["2020-12-05", "Tecnologia", "50.00", "Google"],
        ]

        out1, out2 = reconcile_accounts(txs1, txs2)

        self.assertEqual(
            out1,
            [
                ["2020-12-04", "Tecnologia", "16.00", "Bitbucket", "MISSING"],
                ["2020-12-04", "Jurídico", "60.00", "LinkSquares", "MISSING"],
                ["2020-12-05", "Tecnologia", "50.00", "AWS", "MISSING"],
            ],
        )

        self.assertEqual(
            out2,
            [
                ["2020-12-05", "Tecnologia", "49.99", "AWS", "MISSING"],
                ["2020-12-10", "Jurídico", "60.00", "LinkSquares", "MISSING"],
                ["2020-12-05", "Tecnologia", "50.00", "Google", "MISSING"],
            ],
        )


if __name__ == "__main__":
    unittest.main()
