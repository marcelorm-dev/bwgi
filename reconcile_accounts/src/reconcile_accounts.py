from datetime import datetime, timedelta


def reconcile_accounts(transactions1: list[list[str]], transactions2: list[list[str]]):
    txs_list_1 = [row[:] for row in transactions1]
    txs_list_2 = [row[:] for row in transactions2]

    for tx1 in txs_list_1:
        tx2 = get_transaction(tx1, txs_list_2)

        if tx2 is not None:
            tx1.append("FOUND")
            tx2.append("FOUND")
        else:
            tx1.append("MISSING")

    for tx2 in txs_list_2:
        if len(tx2) < 5:
            tx2.append("MISSING")

    return txs_list_1, txs_list_2


def calculate_date(data_str: str, delta: int) -> str:
    new_date = datetime.strptime(data_str, "%Y-%m-%d") + timedelta(days=delta)
    return str(new_date.date())


def get_transaction(tx: list[str], transactions: list[list[str]]):
    result = None

    for delta in [-1, 0, 1]:
        date_str, department, value, beneficiary = tx

        possible_tx = [calculate_date(date_str, delta), department, value, beneficiary]
        if possible_tx in transactions:
            result = transactions[transactions.index(possible_tx)]
            break

    return result
