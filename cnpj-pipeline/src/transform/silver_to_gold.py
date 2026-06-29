# src/transform/silver_to_gold.py
import os
from pathlib import Path
from pyspark.sql import SparkSession
from pyspark.sql.functions import year, to_date, col
from delta import configure_spark_with_delta_pip
import logging

logger = logging.getLogger(__name__)


def get_spark():
    builder = (
        SparkSession.builder.appName("SilverToGold")
        .config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension")
        .config("spark.sql.catalog.spark_catalog", "org.apache.spark.sql.delta.catalog.DeltaCatalog")
    )
    return configure_spark_with_delta_pip(builder).getOrCreate()


def create_gold_layer(tipo: str = "empresas", gold_name: str = "dim_empresas"):
    spark = get_spark()
    data_dir = Path(os.getenv("DATA_DIR", "/opt/airflow/data"))

    silver_path = str(data_dir / "silver" / tipo)
    gold_path = str(data_dir / "gold" / gold_name)

    df = spark.read.format("delta").load(silver_path)

    # Data Quality
    df = df.dropna(subset=["cnpj_basico"])
    df = df.filter(col("cnpj_basico").isNotNull())

    # Deduplicação
    df = df.dropDuplicates(["cnpj_basico"])

    if "data_abertura" in df.columns:
        df = df.withColumn("ano_abertura", year(to_date("data_abertura")))

    df.write.format("delta").mode("overwrite").save(gold_path)

    logger.info(f"Gold criado com sucesso em: {gold_path}")
    spark.stop()
    return gold_path