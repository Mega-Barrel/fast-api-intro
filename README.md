### FastAPI Introduction

**Tea API**: Introduction to FastAPI with CRUD Example

This project is a introduction to **Create, Read, Update, Delete (CRUD)** API built using the **FastAPI** framework in Python.

### Installation
**Clone the repository:**
```bash
git clone [YOUR_REPO_URL]
cd tea-api
```

**Install dependencies:**
```bash
pip install -r requirements.txt
```

### Endpoints
- / [GET]: Health check and welcome message.
- /teas [GET]: Get a list of all teas.
- /teas [POST]: Add a new tea.
- /teas/{tea_id} [PUT]: Replace a tea record.
- /teas/{tea_id} [DELETE]: Remove a tea record.


### Running the Application
Start the server using `uvicorn`. The API will run on `http://127.0.0.1:8000`.

```bash
uvicorn main:app --reload
```

### Example
Add a Tea record [POST]
```bash
curl -X POST "http://127.0.0.1:8000/teas" \
-H "Content-Type: application/json" \
-d '{"id": 1, "name": "Earl Grey", "origin": "Sri Lanka"}'
```

Get all Teas [GET]
```bash
curl -X POST "http://127.0.0.1:8000/teas"
```

Delete a Tea [DELETE]
```bash
curl -X DELETE "http://127.0.0.1:8000/teas/1"
```