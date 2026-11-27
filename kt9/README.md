```
cd kt9
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pytest
uvicorn app:app --port 8000    # http://localhost:8000/doc
```
