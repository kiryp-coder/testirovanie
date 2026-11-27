```
cd kt5
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pytest
npx allure-commandline serve allure-results    # отчёт Allure
```
