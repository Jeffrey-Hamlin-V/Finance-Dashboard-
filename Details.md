What am i doing here?

As a user i want to upload a csv file that contains monthly transactions. Then i want the app to give me a dashboard that summarises the month. I want the transactions to be categorised automatically so that i know where im spending it. I also want all these data to be stored in a database so that i can view how it goes in the long run. 

Why?

All the apps i have used so far doesnt let you upload your statement and give a dashboard. you have to enter each transactions manually and then you get insights. 

Updated MVP “Done” Scope
Goal: Full end‑to‑end flow (upload → clean/categorise → dashboard → DB storage) with minimal viable auth.
Functional scope (must have)
Allow a user to “register” (create username/password) and “log in” (check username/password against DB plaintext match).
Let a logged‑in user upload a CSV file containing one month of transactions (one supported bank format).
Parse CSV, clean/normalise data into standard schema.
Auto‑categorise transactions into fixed categories (e.g., Income, Rent, Groceries, Utilities, Transport, Entertainment, Other).
Store cleaned/categorised transactions in PostgreSQL, linked to user and statement.
Generate D3.js dashboard for selected month: total income/expenses, spend by category (pie/bar), simple time view (daily expenses).
“History” dashboard aggregating all user statements (total by category, per month).

Non‑functional scope
Reject invalid CSV (non‑CSV, >5MB) with clear errors.
Handle 1000s of transactions without timeout.
Basic error messages (upload/login fail, etc.).
Clean project structure (backend, ml/processing, frontend, db/migrations) + README.

Out of scope for v1
Hashing, OAuth, 2FA.
ML format detection/multi‑bank.
Advanced ML categorisation.
Budgets/alerts/multi‑currency.


Tech Stack

Backend API: FastAPI
Database: PostgreSQL  
DB ORM: SQLAlchemy
DB Driver: asyncpg
CSV Processing: pandas
Data Validation: Pydantic
Frontend: HTML/CSS/JS + D3.js
Dev Server: uvicorn
Project Mgmt: Git/GitHub

​
