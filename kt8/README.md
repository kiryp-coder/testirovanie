```
cd kt8
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pytest --cov=app --cov-report=term --alluredir=allure-results    # тесты, покрытие и результаты для Allure
npx allure-commandline serve allure-results                       # отчёт Allure
```
