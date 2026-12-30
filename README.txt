# Week 6 Assessment - Python 3.12

This folder contains four independent solutions based on the supplied Week 6 assessment PDF.

## Requirements
- Python 3.12
- VS Code
- For Task 3 only: FastAPI and Uvicorn

## Setup in VS Code (Windows)
1. Create/open a folder named `Week6_Assessment`.
2. Copy the four `.py` files into that folder.
3. Open VS Code Terminal: Terminal -> New Terminal.
4. Create a virtual environment:
   `py -3.12 -m venv venv`
5. Activate it:
   PowerShell: `.\venv\Scripts\Activate.ps1`
   Command Prompt: `venv\Scripts\activate.bat`
6. Run Tasks 1, 2 and 4:
   `python task1_agent_audit.py`
   `python task2_parallel_retry.py`
   `python task4_router_agents.py`

## Task 3 setup and run
1. Install packages inside the activated venv:
   `python -m pip install fastapi uvicorn`
2. Start the API:
   `uvicorn task3_human_approval:app --reload`
3. Open `http://127.0.0.1:8000/docs`.
4. Test `POST /refund-request` with:
   `{"order_id":"1042","reason":"Item arrived damaged"}`
5. Copy the returned `id`.
6. Test `GET /pending-actions`.
7. Approve using `POST /pending-actions/{id}/approve`, or reject using `POST /pending-actions/{id}/reject`.
8. Test `GET /safety-demo`.

## Expected demonstrations
- Task 1: get_order -> check_policy -> issue_refund returns PENDING APPROVAL; full audit is written to `task1_audit.jsonl`.
- Task 2: sequential vs parallel timings, retry after a simulated timeout, and three completed runs.
- Task 3: approval executes the demo refund; rejection does not issue it; injection note is ignored; sixth request in one hour receives HTTP 429.
- Task 4: 9/9 routing tests, six-line architecture explanation, and combined parallel sub-task result.

## Important notes
- Task 3 uses in-memory dictionaries for a classroom demonstration. Pending actions and rate-limit counters reset when the server restarts. A production system should use a database, authentication, durable audit logs, and a real approval identity.
- The refund execution is simulated; it does not connect to a real payment provider.
- Task 1 writes an audit file in the current working directory. Email addresses are masked in the audit observations.
