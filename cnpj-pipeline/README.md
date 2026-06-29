# CNPJ Medallion Pipeline

Pipeline containerizado com Airflow + Spark + Delta Lake para processar Dados Abertos CNPJ.

## Como executar

```bash
cp .env .env
make up
make run
```

## Arquitetura

- **Bronze**: Dados brutos em CSV
- **Silver**: Tabelas Delta com tratamento básico
- **Gold**: Visão agregada (empresas ativas por CNAE e UF)

O pipeline foi projetado para ser executado com apenas dois comandos e segue as boas práticas da stack da Teddy Open Finance.

# Pipeline CNPJ - ETL com Delta Lake

Pipeline de extração, transformação e carga de dados do CNPJ usando arquitetura **Medallion** (Bronze → Silver → Gold) com Delta Lake.

## Estrutura do Projeto
## Camadas do Pipeline

- **Bronze**: Dados brutos extraídos diretamente da fonte (CSV). Estrutura particionada por data (`year=`, `month=`, `day=`).
- **Silver**: Dados limpos, com deduplicação e validações básicas. Armazenados em formato Delta Lake.
- **Gold**: Dados agregados e prontos para consumo (ex: `dim_empresas`). Também em formato Delta Lake.

## Dependências

Instale as dependências com o seguinte comando:

pip install -r requirements.txt

**requirements.txt** tem:
pandas
pyarrow
deltalake

## Como Rodar Localmente (Sem Docker)

1. Clone o repositório e entre na pasta:
git clone <seu-repositorio>
cd cnpj-pipeline

2. Instale as dependências:
pip install -r requirements.txt

3. Execute o teste local:
python test_pipeline_local.py


Esse script cria dados fictícios, processa as três camadas e gera a estrutura Delta Lake automaticamente.

## Comandos do Makefile

make help                 # Lista todos os comandos disponíveis
make run-pipeline         # Executa o pipeline completo
make test-local           # Roda o teste local
make clean                # Remove arquivos gerados


## Observações Importantes

- O pipeline está configurado para funcionar com **pandas + Delta Lake** localmente.
- Para ambiente de produção com Spark, será necessário ajustar os scripts de transformação para usar PySpark.
- Os dados são particionados por data na camada Bronze.
- Todas as camadas Silver e Gold utilizam formato **Delta Lake** com `_delta_log`.

## Próximos Passos

- Adicionar mais regras de data quality
- Implementar versionamento com Delta Lake
- Criar DAGs no Airflow