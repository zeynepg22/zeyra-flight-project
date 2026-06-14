# Zeyra Flight Roster System

A complete microservices-based airline crew management and roster system built with Django REST Framework and React.

## Architecture

```text
                      │ Internal HTTP requests
          ┌───────────┴────────────┐
          ▼                        ▼
┌──────────────────┐    ┌─────────────────────────┐
│  FLIGHT & PASS.  │    │  CREW API               │
│  Django REST     │    │  Django REST             │
│  Port 8000       │    │  Port 8002               │
│                  │    │                          │
│  - Flights DB    │    │  - Pilots DB             │
│  - Passengers    │    │  - Cabin Crew DB         │
│  - Airports      │    │  - Vehicle qualifications│
│  - Aircraft      │    │                          │
└──────────────────┘    └─────────────────────────┘
```

---

## Features

| Feature | Description |
|---|---|
| **User Registration & Auth** | Secure login & sign up with JWT access/refresh token rotation. |
| **Flight Dashboard** | Real-time flight listing with multi-field filtering. |
| **Interactive Cabin Map** | Clickable seat map for Boeing 737, 777, and Airbus A320. |
| **Roster Auto-generation** | Crew auto-assigned by vehicle type and route distance. |
| **Manual Crew Override** | Dispatcher can swap pilots/cabin crew via a modal. |
| **EASA FTL Validation** | 7-day / 28-day hour limits and rest period enforcement. |
| **Legendary Crew Roster** | Fly with legendary pilots like Vecihi Hürkuş, Sabiha Gökçen, and Amelia Earhart! |
| **Role-Based Access** | Standard user vs. `viewonly` permission tiers. |
| **ICS Calendar Export** | Export crew assignments as `.ics` calendar files. |

---

## Tech Stack

### Backend

| Layer | Technology |
|---|---|
| Framework | Django 5.2 + Django REST Framework 3.16 |
| Auth | `djangorestframework-simplejwt` 5.5 |
| Database | SQLite (dev) → PostgreSQL (prod target) |
| CORS | `django-cors-headers` |

### Frontend

| Layer | Technology |
|---|---|
| Framework | React 18 + Vite |
| Routing | React Router v6 |
| HTTP Client | Axios |

---

## Project Structure

```text
Flight_Project/
├── README.md
├── requirements.txt                    
├── .gitignore                          # Secures databases (db.sqlite3)
├── FlightProject-main/
│   ├── passenger_flight/               # Flight & Passenger API (Port 8000)
│   ├── Main_System/                    # Orchestrator + Auth (Port 8001)
│   └── pilot_cabin/                    # Crew API (Port 8002)
└── flight_roster_system/               # React Frontend (Port 5173)
```

---

## Getting Started

### 1. Backend Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Set up each Django service:

```bash
# Service 1 — Flight & Passenger API
cd FlightProject-main/passenger_flight/flight_info_project
python manage.py migrate
python manage.py runserver 8000

# Service 2 — Main System (new terminal)
cd ../../Main_System
python manage.py migrate
python manage.py runserver 8001

# Service 3 — Crew API (new terminal)
cd ../../pilot_cabin/flight_roster_project
python manage.py migrate
python manage.py runserver 8002
```

### 2. Frontend Setup

```bash
cd flight_roster_system
npm install
echo "VITE_API_URL=http://localhost:8001" > .env
npm run dev
# → http://localhost:5173
```

---

## Admin & Demo Accounts

### Backend Django Admin Panels:
You can manage the database directly from these panels:
* **Flights & Passengers:** `http://localhost:8000/admin`
* **Users & Registration:** `http://localhost:8001/admin`
* **Pilots & Cabin Crew:** `http://localhost:8002/admin`

* **Superuser Credentials:**
  * **Username:** `zeyragunden`
  * **Password:** `zeynepazra22`

### Frontend View-Only Account:
To test the restricted standard user view (redirects directly to Saved Rosters without edit permissions):
* **Username:** `viewonly`
* **Password:** `viewonly`

---

## API Reference

### Auth (Port 8001)

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/api/token/` | Obtain JWT tokens (Login) |
| `POST` | `/api/register/` | Register a new user |
| `POST` | `/api/token/refresh/` | Refresh access token |

### Roster (Port 8001, requires JWT)

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/api/roster/create/` | Create or update a roster |
| `GET` | `/api/roster/detail/{flight_number}/` | Fetch saved roster |
| `GET` | `/api/roster/list-saved/` | List all saved JSON rosters |
| `GET` | `/api/roster/{flight_number}/export.ics/` | Download ICS calendar file |
| `GET` | `/api/roster/dashboard-stats/` | Crew + roster counts |
