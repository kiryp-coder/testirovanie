```
cd kt10
docker compose up -d    # база PostgreSQL
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python run_queries.py    # 5 запросов
pytest
docker compose stop
```
