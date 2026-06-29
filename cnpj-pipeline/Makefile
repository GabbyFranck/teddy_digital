.PHONY: up down run test clean

up:
	docker-compose up -d --build

down:
	docker-compose down

run:
	docker-compose exec airflow-webserver airflow dags trigger cnpj_medallion_pipeline

test:
	docker-compose exec airflow-webserver python -m pytest tests/ -v || true

clean:
	docker-compose down -v
	rm -rf logs/