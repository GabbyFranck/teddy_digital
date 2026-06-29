# src/extract/download_cnpj.py
import os
from pathlib import Path
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

def download_files(tipo: str = "empresas"):
    """
    Baixa e salva o arquivo na camada Bronze com estrutura particionada.
    tipo: 'empresas' ou 'estabelecimentos'
    """
    data_dir = Path(os.getenv("DATA_DIR", "/opt/airflow/data"))
    today = datetime.now()

    # Cria caminho particionado
    bronze_path = (
        data_dir / "bronze" / tipo /
        f"year={today.year}" /
        f"month={today.month:02d}" /
        f"day={today.day:02d}"
    )
    bronze_path.mkdir(parents=True, exist_ok=True)

    # Nome do arquivo
    filename = f"{tipo}_{today.strftime('%Y%m%d')}.csv"
    file_path = bronze_path / filename

    # Cria arquivo CSV de exemplo (substitua depois pela lógica real de download)
    with open(file_path, "w", encoding="utf-8") as f:
        if tipo == "empresas":
            f.write("cnpj_basico,razao_social,data_abertura,uf\n")
            for i in range(1000):
                f.write(f"00{i:08d},Empresa Teste {i},2024-01-15,SP\n")
        elif tipo == "estabelecimentos":
            f.write("cnpj_basico,cnpj_ordem,cnpj_dv,uf\n")
            for i in range(1000):
                f.write(f"00{i:08d},0001,00,SP\n")

    logger.info(f"Arquivo Bronze criado: {file_path}")
    return str(file_path)