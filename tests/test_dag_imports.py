from pathlib import Path

from airflow.models import DagBag


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def test_dag_imports() -> None:
    dag_bag = DagBag(dag_folder=str(PROJECT_ROOT / "dags"), include_examples=False)

    assert dag_bag.import_errors == {}
    assert "hello_world" in dag_bag.dags
