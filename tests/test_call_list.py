import pandas as pd

from src.call_list import shortlist


def test_ties_sort_by_id_and_limit_to_forty():
    ids = [f"C{i:03d}" for i in range(45, 0, -1)]
    scores = pd.DataFrame({"Customer_ID": ids, "p_buy": [0.4] * len(ids)})
    assert shortlist(scores)["Customer_ID"].tolist() == sorted(ids)[:40]
