"""Roda o caderno do Databricks em um Spark local e compara com o resultado em Pandas."""

import json
from pathlib import Path

import pandas as pd
import pytest

pytest.importorskip("pyspark", reason="instale com: pip install -e .[spark]")
from pyspark.sql import SparkSession  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK = ROOT / "databricks" / "coreops_pyspark.ipynb"


@pytest.fixture(scope="module")
def resultado():
    spark = (
        SparkSession.builder.master("local[2]")
        .appName("coreops-testes")
        .config("spark.sql.shuffle.partitions", 4)
        .config("spark.ui.enabled", False)
        .getOrCreate()
    )
    escopo = {"spark": spark}
    with pytest.MonkeyPatch.context() as patch:
        patch.chdir(NOTEBOOK.parent)
        for celula in json.loads(NOTEBOOK.read_text(encoding="utf-8"))["cells"]:
            # A última célula grava tabelas Delta, que só existem no Databricks.
            if celula["cell_type"] == "code" and "databricks" not in celula["metadata"].get("tags", []):
                exec("".join(celula["source"]), escopo)
        yield escopo
    spark.stop()


def test_incidentes_iguais_aos_do_pandas(resultado):
    esperado = pd.read_csv(ROOT / "data/processed/incidents.csv", parse_dates=["opened_at", "closed_at"])
    linhas = [linha.asDict() for linha in resultado["incidentes"].collect()]
    colunas = ["incident_id", "host_name", "interface_name", "unit", "city", "state", "regional", "operator", "circuit",
               "ip", "technology", "speed_mbps", "duration_minutes", "is_active", "severity", "match_method"]
    assert sorted(tuple(linha[c] for c in colunas) for linha in linhas) == sorted(
        esperado[colunas].itertuples(index=False, name=None)
    )
    for coluna in ("opened_at", "closed_at"):
        obtido = {linha["incident_id"]: linha[coluna].timestamp() for linha in linhas if linha[coluna]}
        datas = esperado.dropna(subset=[coluna])
        assert obtido == {i: d.timestamp() for i, d in zip(datas["incident_id"], datas[coluna])}


def test_indicadores_iguais_aos_do_pandas(resultado):
    esperado = pd.read_csv(ROOT / "data/processed/provider_kpis.csv")
    linhas = [linha.asDict() for linha in resultado["indicadores"].collect()]
    assert sorted(tuple(linha[c] for c in esperado.columns) for linha in linhas) == sorted(
        esperado.itertuples(index=False, name=None)
    )


def test_qualidade_igual_a_do_pandas(resultado):
    esperado = json.loads((ROOT / "data/processed/quality_summary.json").read_text(encoding="utf-8"))
    metodos = {linha["match_method"]: linha["count"] for linha in resultado["ligados"].groupBy("match_method").count().collect()}
    assert resultado["eventos"].count() == esperado["raw_events"]
    assert resultado["ruido"] == esperado["noise_discarded"]
    assert resultado["repetidos"] == esperado["duplicates_removed"]
    assert metodos["host_interface"] == esperado["host_interface_matches"]
    assert metodos["circuit_fallback"] == esperado["circuit_fallback_matches"]
    assert metodos.get("unmatched", 0) == esperado["unmatched_events"]


def test_problema_repetido_nao_abre_outro_incidente(resultado):
    spark = resultado["spark"]
    modelo = resultado["ligados"].where("event_id = '1001'").drop("event_id", "status", "event_time")
    sequencia = spark.createDataFrame(
        [("A", "RECOVERY", "2026-07-01 07:00"), ("B", "PROBLEM", "2026-07-01 08:00"), ("C", "PROBLEM", "2026-07-01 08:30"),
         ("D", "RECOVERY", "2026-07-01 09:00"), ("E", "PROBLEM", "2026-07-01 10:00")],
        "event_id STRING, status STRING, horario STRING",
    ).selectExpr("event_id", "status", "CAST(horario AS TIMESTAMP) AS event_time")
    linhas = resultado["montar_incidentes"](modelo.crossJoin(sequencia)).orderBy("opened_at").collect()
    assert [(linha["incident_id"], linha["is_active"]) for linha in linhas] == [("INC-B", False), ("INC-E", True)]
    assert linhas[0]["duration_minutes"] == 60
