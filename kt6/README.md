```
cd kt6
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pytest --cov --cov-report=term-missing    # тесты и покрытие кода
pytest --cov --cov-report=html            # отчёт в htmlcov/index.html
```
