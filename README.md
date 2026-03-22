# Medical Rep Reporting System - Starter

## Features
- CRUD for Grades, Regions, Contacts

## Setup

1. Clone the repo and `cd` into it.
2. Create & activate a virtual env:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install requirements:
   ```
   pip install -r requirements.txt
   ```
4. Run the app:
   ```
   uvicorn app.main:app --reload
   ```
5. Access docs:  
   [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## Example Data

You can import `example_data.sql` with any SQLite tool, or add via API.
