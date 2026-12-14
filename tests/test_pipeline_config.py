import ast
from pathlib import Path


def test_pipeline_retry_configuration():
    pipeline_path = (
        Path(__file__).resolve().parents[1]
        / "dags"
        / "pipeline.py"
    )

    assert pipeline_path.exists()

    source = pipeline_path.read_text(encoding="utf-8")
    tree = ast.parse(source)

    retry_values = {}

    for node in ast.walk(tree):
        if isinstance(node, ast.Dict):
            for key, value in zip(node.keys, node.values):
                if (
                    isinstance(key, ast.Constant)
                    and key.value in ("retries", "retry_delay")
                ):
                    retry_values[key.value] = value

    assert "retries" in retry_values
    assert retry_values["retries"].value == 2

    retry_delay = retry_values["retry_delay"]

    assert isinstance(retry_delay, ast.Call)
    assert retry_delay.func.id == "timedelta"
    assert retry_delay.keywords[0].arg == "minutes"
    assert retry_delay.keywords[0].value.value == 1
