from pathlib import Path


def test_only_split_task_mentions_the_sealed_label_file():
    for module in Path("src").glob("*.py"):
        if module.name not in ("split.py", "test_once.py"):
            assert "test_labels.parquet" not in module.read_text()
