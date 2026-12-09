from pathlib import Path


def test_only_split_and_final_scoring_mention_the_sealed_labels():
    for module in Path("src").glob("*.py"):
        if module.name not in {"split.py", "test_once.py"}:
            assert "test_labels.parquet" not in module.read_text()
