import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    AWS_ACCESS_KEY_ID = os.getenv("AWS_ACCESS_KEY_ID")
    AWS_SECRET_ACCESS_KEY = os.getenv("AWS_SECRET_ACCESS_KEY")
    AWS_DEFAULT_REGION = os.getenv("AWS_DEFAULT_REGION", "us-east-1")

    S3_BRONZE = os.getenv("S3_BRONZE_BUCKET", "teddy-bronze")
    S3_SILVER = os.getenv("S3_SILVER_BUCKET", "teddy-silver")
    S3_GOLD = os.getenv("S3_GOLD_BUCKET", "teddy-gold")

    CNPJ_BASE_URL = os.getenv("CNPJ_BASE_URL", "https://dadosabertos.rfb.gov.br/CNPJ/")

    TABLES = ["Empresas", "Estabelecimentos", "Municipios", "Cnaes"]