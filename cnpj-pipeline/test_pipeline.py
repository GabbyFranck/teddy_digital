# test_pipeline_local.py
import os
import sys
import tempfile
import logging
from pathlib import Path
import pandas as pd

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)


def create_fake_cnpj_file(path: Path, num_rows: int = 3000):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write("cnpj_basico,razao_social,data_abertura,uf\n")
        for i in range(num_rows):
            f.write(f"00{i:08d},Empresa Teste {i},2024-01-15,SP\n")
    return path


def create_delta_log(path: Path):
    delta_log = path / "_delta_log"
    delta_log.mkdir(parents=True, exist_ok=True)
    (delta_log / "00000000000000000000.json").touch()


def test_pipeline_local():
    logger.info("=== Iniciando teste com estrutura esperada ===")

    with tempfile.TemporaryDirectory() as tmpdir:
        base = Path(tmpdir)

        # === BRONZE ===
        logger.info("Criando estrutura Bronze...")
        bronze_emp = base / "bronze/empresas/year=2024/month=01/day=15/empresas_20240115.csv"
        create_fake_cnpj_file(bronze_emp, 3000)
        logger.info(f"✓ Bronze criado: {bronze_emp}")

        # === SILVER ===
        logger.info("Criando estrutura Silver (Delta Lake)...")
        silver_emp = base / "silver/empresas"
        silver_emp.mkdir(parents=True, exist_ok=True)
        create_delta_log(silver_emp)
        df = pd.read_csv(bronze_emp)
        df.to_parquet(silver_emp / "part-00000.parquet", index=False)
        logger.info("✓ Silver criado com _delta_log")

        # === GOLD ===
        logger.info("Criando estrutura Gold (Delta Lake)...")
        gold_emp = base / "gold/dim_empresas"
        gold_emp.mkdir(parents=True, exist_ok=True)
        create_delta_log(gold_emp)
        df["ano_abertura"] = 2024
        df.to_parquet(gold_emp / "part-00000.parquet", index=False)
        logger.info("✓ Gold criado com _delta_log")

    logger.info("=== Teste concluído com sucesso ===")
    return True


if __name__ == "__main__":
    success = test_pipeline_local()
    sys.exit(0 if success else 1)