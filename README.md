# Expense Tracker (L7 Informatics Internship Assignment)

Simple Python Flask-based Expense Tracker implementing assignment requirements:
- Log daily expenses
- Categorize expenses (Food, Transport, Entertainment, Others)
- Set monthly budgets per category
- Alerts when spending exceeds budget (simple console/email stub)
- Basic reports: total spending per month, compare spending vs budget

## Quick start (local)
1. Create virtualenv:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
2. Initialize DB:
   ```bash
   flask db-init
   ```
3. Run:
   ```bash
   flask run
   ```
4. Open: http://127.0.0.1:5000

## Docker
Build & run:
```bash
docker build -t expense-tracker .
docker run -p 5000:5000 expense-tracker
```
Or with docker-compose:
```bash
docker-compose up --build
```

## Repo layout
- app/ : Flask app package
- migrations/ : DB migration helper (not full Alembic; simple script)
- tests/ : basic tests
- Dockerfile, docker-compose.yml

## Notes
This is a starter project intended for the assignment. Customize and extend as needed.
