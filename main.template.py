from beangulp import Ingest
from collections import OrderedDict
from importers.bt import importer as bt
from importers.revolut import importer as revolut
import sys
from os import path
sys.path.insert(0, path.join(path.dirname(__file__)))

bt_debit_dict = OrderedDict([
    ("Comision incasare", "Expenses:Fees"),
    ("Comision ridicare", "Expenses:Fees"),
])
bt_credit_dict = OrderedDict([
    ("eMAG", "Income:EMAG"),
])

revolut_debit_dict = OrderedDict([
    (r"\(TRANSFER\) Revolut", "Expenses:Revolut"),
    (r"\(TRANSFER\) To", "Expenses:People"),
    (r"\(EXCHANGE\)", "Expenses:Exchange"),
])
revolut_credit_dict = OrderedDict([
    (r"\(TRANSFER\) Revolut", "Income:Revolut"),
    (r"\(TOPUP\)", "Income:Transfer"),
    (r"\(TRANSFER\) From", "Income:People"),
    (r"\(EXCHANGE\)", "Income:Exchange"),
])

importers = (
    bt.Importer(
        currency="RON",
        bank_account="Assets:Bank:BT",
        debit_dict=bt_debit_dict,
        credit_dict=bt_credit_dict,
    ),
    revolut.Importer(
        currency="RON",
        bank_account="Assets:Bank:Revolut",
        debit_dict=revolut_debit_dict,
        credit_dict=revolut_credit_dict,
    )
)

if __name__ == "__main__":
    ingest = Ingest(importers)
    ingest()
