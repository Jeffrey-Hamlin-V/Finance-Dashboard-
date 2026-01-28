# Financial Dashboard v1 - Complete Project Plan

## Project Overview
A full-stack financial management application that allows users to upload bank statements (CSV), automatically categorize transactions, and visualize spending patterns using D3.js dashboards.

---

## User Stories & Requirements

### Core User Stories
1. **User Authentication**
   - As a user, I want to create an account with username/password
   - As a user, I want to log in to access my financial data
   - (v1: Plaintext password matching from database)

2. **CSV Upload & Processing**
   - As a user, I want to upload a CSV bank statement
   - As a user, I want the system to automatically clean and normalize the data
   - As a user, I want transactions automatically categorized into predefined categories

3. **Data Storage**
   - As a user, I want all my transactions stored in a database
   - As a user, I want to view all my historical data

4. **Dashboard & Visualization**
   - As a user, I want to see a monthly dashboard showing spending by category (pie/bar chart)
   - As a user, I want to see total income vs expenses
   - As a user, I want to view historical trends across all months

### MVP Scope (v1 - In Scope)
- ✅ User registration/login (plaintext password)
- ✅ CSV upload handling
- ✅ Basic rules-based data cleaning and categorization
- ✅ Transaction storage in database
- ✅ Monthly dashboard (category breakdown, income/expenses)
- ✅ Historical aggregated dashboard

### Out of Scope (v2+)
- Password hashing/security (future)
- Multi-bank format detection via ML
- Advanced ML categorization
- Budget alerts, recurring transaction detection
- Multi-currency support
- Export/download features

---

## Technology Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| Backend API | FastAPI 0.128.0 | Web server, REST endpoints, file uploads |
| Database | SQLite (dev), PostgreSQL (production) | Store users and transactions |
| ORM | SQLAlchemy 2.0.46 | Map Python objects to database tables |
| DB Driver | asyncpg 0.31.0 | Async database connection |
| CSV Processing | pandas 3.0.0 | Parse and clean bank statements |
| Data Validation | Pydantic 2.12.5 | API request/response models |
| Frontend | HTML/CSS/JS + D3.js | User interface and visualizations |
| Server | uvicorn 0.40.0 | ASGI server for FastAPI |
| Version Control | Git/GitHub | Code repository |

---

## Database Schema

### Table: users
```
userid (INT, PRIMARY KEY)
username (VARCHAR(50), UNIQUE)
password (VARCHAR(100))
name (VARCHAR(100))
timestamp (DATETIME)
```

### Table: statements
```
id (INT, PRIMARY KEY)
userid (INT, FOREIGN KEY → users.userid)
timestamp (DATETIME)
description (VARCHAR)
amount (FLOAT) — positive for income, negative for expenses
category (VARCHAR(50)) — e.g., 'Income', 'Groceries', 'Rent'
day (DATE)
time (TIME, optional)
```

---

## Project Architecture

### Folder Structure
```
financial_dashboard/
├── backend/
│   ├── __init__.py
│   ├── database.py          # SQLAlchemy setup, DB connection
│   ├── models.py            # ORM models (User, Statement)
│   ├── schemas.py           # Pydantic validation models
│   ├── crud.py              # Database CRUD operations
│   ├── main.py              # FastAPI app + endpoints
│   └── processing.py        # CSV cleaning & categorization (next)
├── frontend/                # HTML/JS/D3 (to be created)
│   ├── index.html           # Login/Register page
│   ├── upload.html          # CSV upload form
│   ├── dashboard.html       # Monthly dashboard with D3
│   └── history.html         # Historical trends
├── create_tables.py         # Initialize database tables
├── requirements.txt         # Python dependencies
├── financial_dashboard.db   # SQLite database file
├── schema.sql              # Database schema (reference)
├── README.md               # Project documentation
└── .gitignore              # Git ignore rules
```

### API Endpoints (v1)

#### Authentication
- `POST /register` — Create new user account
  - Request: `{username, password, name}`
  - Response: `{userid, username, name}`
  
- `POST /login` — Login with credentials
  - Request: `{username, password}`
  - Response: `{message, userid, username}`

#### Statements (Next Phase)
- `POST /upload` — Upload CSV file
  - Process CSV → clean → categorize → store in DB
  - Response: `{message, statement_id, rows_processed}`

- `GET /statements/{userid}` — Get all user transactions
  - Response: List of Statement objects

- `GET /dashboard/monthly?userid=X&year=YYYY&month=MM` — Monthly dashboard data
  - Response: `{category_totals, total_income, total_expenses}`

- `GET /dashboard/history?userid=X` — Historical aggregated data
  - Response: `{monthly_breakdown, yearly_totals}`

---

## Development Flow (Completed ✅ & Next)

### Phase 1: Backend Setup & Auth ✅
1. ✅ Project structure + environment
2. ✅ Database schema design
3. ✅ SQLAlchemy models (User, Statement)
4. ✅ Pydantic schemas for validation
5. ✅ CRUD operations (get/create user)
6. ✅ FastAPI app + /register, /login endpoints
7. ✅ Test auth via Swagger docs

### Phase 2: CSV Upload & Processing (Next)
1. Create `backend/processing.py` — CSV cleaning rules
2. Add `POST /upload` endpoint
3. Parse CSV → extract transactions
4. Categorize transactions (rules-based)
5. Store in database
6. Test with sample bank statement CSV

### Phase 3: Dashboard Data Endpoints (Next)
1. Add `GET /dashboard/monthly` endpoint
2. Query database by userid + date range
3. Calculate category totals, income/expenses
4. Return JSON for D3 visualization

### Phase 4: Frontend Integration (Next)
1. Create HTML login/register page
2. Create upload form page
3. Integrate D3.js dashboard visualization
4. Connect frontend to API endpoints
5. Add error handling and loading states

### Phase 5: Testing & Deployment (v1.1)
1. Write unit tests for CRUD and processing
2. Integration tests for endpoints
3. Containerize with Docker (optional)
4. Deploy to cloud (Railway, Render, etc.)

---

## Key Design Decisions

### Why SQLite for v1?
- Zero setup, single file database
- Perfect for development and testing
- Can migrate to PostgreSQL with one-line DATABASE_URL change
- Shows knowledge of when to simplify

### Why Rules-Based Categorization First?
- Fast to implement
- No training data needed
- Can iterate based on real user feedback
- ML model (v1.1) will improve on this baseline

### Why FastAPI?
- Modern Python framework
- Auto-generated API documentation (Swagger UI)
- Type safety with Pydantic
- Perfect for ML integration
- Portfolio value: Shows knowledge of current best practices

### Why SQLAlchemy ORM?
- Handles SQL generation automatically
- Type-safe database queries
- Easy to add migrations later (Alembic)
- Industry standard

---

## Categories (v1 Fixed List)
```
Income
Rent
Groceries
Utilities
Transport
Entertainment
Shopping
Dining
Healthcare
Other
```

---

## CSV Processing Logic (Rules-Based, v1)

### Input CSV Format Assumptions
```
Date, Description, Amount, Balance
```

### Cleaning Steps
1. Remove header rows
2. Parse dates (flexible format detection)
3. Convert amounts to FLOAT (handle currency symbols)
4. Trim whitespace from descriptions

### Categorization Rules (Keyword Matching)
```
Keywords → Category
'rent', 'landlord' → Rent
'tesco', 'sainsbury', 'aldi' → Groceries
'electricity', 'gas', 'water' → Utilities
'bus', 'taxi', 'uber' → Transport
'cinema', 'netflix', 'spotify' → Entertainment
'amazon', 'ebay' → Shopping
'restaurant', 'mcdonalds', 'café' → Dining
'pharmacy', 'doctor', 'hospital' → Healthcare
(else) → Other
```

---

## Testing Approach

### Unit Tests
- CRUD operations (create_user, get_user)
- CSV parsing and categorization logic
- Dashboard calculation functions

### Integration Tests
- Full upload flow: CSV → parse → categorize → store
- Dashboard endpoint returns correct aggregations
- Auth endpoints (register → login → access protected route)

### Manual Testing (v1)
- Swagger UI for API endpoint testing
- Sample CSV files for upload testing
- Browser inspection of D3 dashboard rendering

---

## Future Enhancements (v2+)

### ML Model for Format Detection
- Train classifier on multiple bank CSV formats
- Automatically detect column mappings
- Support multiple banks (AIB, Bank of Ireland, N26, etc.)

### Advanced Categorization
- ML model to classify transactions based on:
  - Merchant name embeddings
  - Historical user categorizations
  - Time-based patterns
- Learn from user corrections (feedback loop)

### Additional Features
- Budget tracking and alerts
- Recurring transaction detection
- Duplicate detection
- Multi-currency conversion
- Export to CSV/PDF
- Mobile app (React Native)
- 2FA, OAuth authentication
- Data encryption at rest

### Infrastructure
- Docker containerization
- PostgreSQL for production
- Redis for caching
- Background job queue (Celery)
- CI/CD pipeline (GitHub Actions)
- Monitoring and logging (Sentry, DataDog)

---

## Resume/Portfolio Value

This project demonstrates:

### SDLC (Software Development Lifecycle)
- Requirements gathering (user stories)
- Scope definition (MVP vs future)
- Architecture design (layered architecture)
- Iterative development (phases)
- Version control (Git/GitHub)

### Backend Development
- REST API design (FastAPI)
- Database design and modeling (SQLAlchemy)
- Input validation (Pydantic)
- File upload handling
- Error handling and logging

### Data Processing
- CSV parsing and cleaning
- Business logic implementation (categorization rules)
- Data transformation and normalization

### Machine Learning (v1.1+)
- Training data preparation
- Model selection and training
- Model versioning and evaluation
- Integration with production system

### Data Visualization
- D3.js interactive dashboards
- Financial data representation
- User-friendly UI/UX

### DevOps
- Environment management (venv)
- Dependency management (requirements.txt)
- Database migrations
- Local development setup

### Finance Domain Knowledge
- Bank statement structures
- Transaction categorization
- Income vs expense analysis
- Monthly/historical aggregations

---

## Communication & Collaboration

This project showcases ability to:
- Take high-level requirements and break into actionable steps
- Build iteratively (v1 → v1.1 → v2)
- Make trade-off decisions (SQLite vs PostgreSQL, rules vs ML)
- Document design and architecture
- Test and validate assumptions
- Refactor and improve over time

---

## Success Criteria for v1 Release

- ✅ User can register and login
- ✅ User can upload a CSV bank statement
- ✅ System automatically parses and categorizes transactions
- ✅ Data persists in database
- ✅ Monthly dashboard displays spending breakdown
- ✅ Historical dashboard shows long-term trends
- ✅ All endpoints have error handling
- ✅ Code is well-organized and documented
- ✅ README explains how to setup and run
- ✅ Project is version controlled (Git)

