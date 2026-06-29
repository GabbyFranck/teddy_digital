# src/transform/bronze_to_silver.py
import os
from pathlib import Path
from pyspark.sql import SparkSession
from pyspark.sql.functions import col
from delta import configure_spark_with_delta_pip
import logging

logger = logging.getLogger(__name__)


def get_spark():
    builder = (
        SparkSession.builder.appName("BronzeToSilver")
        .config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension")
        .config("spark.sql.catalog.spark_catalog", "org.apache.spark.sql.delta.catalog.DeltaCatalog")
    )
    return configure_spark_with_delta_pip(builder).getOrCreate()


def process_bronze_to_silver(tipo: str = "empresas"):
    spark = get_spark()
    data_dir = Path(os.getenv("DATA_DIR", "/opt/airflow/data"))

    bronze_path = str(data_dir / "bronze" / tipo)
    silver_path = str(data_dir / "silver" / tipo)

    df = spark.read.option("header", True).csv(bronze_path)

    # Data Quality
    df = df.dropna(subset=["cnpj_basico"])
    df = df.filter(col("cnpj_basico").isNotNull())

    # Deduplicação
    df = df.dropDuplicates(["cnpj_basico"])

    df.write.format("delta").mode("overwrite").save(silver_path)

    logger.info(f"Silver criado com sucesso em: {silver_path}")
    spark.stop()
    return silver_path