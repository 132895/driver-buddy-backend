# DriverBuddy

Production-ready FastAPI + SQLAlchemy cab and driver hiring platform with customer, driver, and admin panels.

## Folder Structure

- `main.py` - FastAPI app, CORS, schema bootstrap, static frontend serving
- `app/database.py` - database engine/session
- `app/models.py` - users, drivers, bookings, vehicles, payments, notifications
- `app/schemas.py` - request/response models
- `app/security.py` - bcrypt password hashing and JWT helpers
- `app/routes/` - auth, booking, driver, and admin APIs
- `frontend/` - HTML/CSS/vanilla JS dashboard, auth, admin, and driver screens
- `schema.sql` - PostgreSQL-compatible SQL schema

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
venv/bin/uvicorn main:app --reload
```

Open:

- Customer auth: `http://127.0.0.1:8000/user-auth.html`
- User dashboard: `http://127.0.0.1:8000/user-dashboard`
- Driver auth: `http://127.0.0.1:8000/auth.html`
- Driver panel: `http://127.0.0.1:8000/dashboard.html`
- Admin panel: `http://127.0.0.1:8000/admin.html`

## Environment

```bash
DATABASE_URL=sqlite:///./driverbuddy.db
SECRET_KEY=replace-with-a-long-random-production-secret
EMAIL=
APP_PASSWORD=
```

Use PostgreSQL in production by setting `DATABASE_URL`, for example:

```bash
DATABASE_URL=postgresql://driverbuddy:password@localhost:5432/driverbuddy
```

## Core APIs

- `POST /register` - customer registration, bcrypt password hash, JWT auto-login, redirects to `/user-dashboard`
- `POST /login` - customer or driver login with role-aware JWT response
- `POST /book-ride` - protected customer ride booking with automatic driver assignment
- `GET /my-rides` - protected customer booking history
- `PUT /cancel-ride` - protected customer ride cancellation
- `GET /available-drivers` - available approved drivers
- `GET /user/summary` - customer dashboard metrics and notifications

## Auth Flow

Customer registration and login both return:

```json
{
  "access_token": "jwt",
  "token_type": "bearer",
  "user_id": 1,
  "role": "user",
  "name": "Customer Name",
  "redirect_url": "/user-dashboard"
}
```

The frontend stores the token in `localStorage.user_token` and sends it as `Authorization: Bearer <token>` for protected dashboard APIs.
