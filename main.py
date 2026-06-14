from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import inspect, text

from app.database import engine
from app import models
from app.routes import admin, drivers, bookings, auth

# 🧱 DB
models.Base.metadata.create_all(bind=engine)


def ensure_sqlite_schema():
    inspector = inspect(engine)
    migrations = {
        "drivers": {
            "city": "VARCHAR DEFAULT 'Ludhiana'",
            "vehicle_type": "VARCHAR DEFAULT 'Sedan'",
            "car_model": "VARCHAR DEFAULT 'DriverBuddy Car'",
            "vehicle_number": "VARCHAR DEFAULT ''",
            "license_number": "VARCHAR DEFAULT ''",
            "service_type": "VARCHAR DEFAULT 'All Services'",
            "status": "VARCHAR DEFAULT 'approved'",
            "latitude": "FLOAT DEFAULT 30.9010",
            "longitude": "FLOAT DEFAULT 75.8573",
            "is_verified": "BOOLEAN DEFAULT 1",
        },
        "users": {
            "surname": "VARCHAR DEFAULT ''",
            "username": "VARCHAR",
            "role": "VARCHAR DEFAULT 'user'",
        },
        "bookings": {
            "customer_email": "VARCHAR",
            "customer_phone": "VARCHAR",
            "service_type": "VARCHAR DEFAULT 'Book Ride'",
            "ride_type": "VARCHAR DEFAULT 'Book Ride'",
            "car_type": "VARCHAR DEFAULT 'Sedan'",
            "car_model": "VARCHAR DEFAULT ''",
            "vehicle_number": "VARCHAR DEFAULT ''",
            "service_date": "VARCHAR DEFAULT ''",
            "start_time": "VARCHAR DEFAULT ''",
            "end_time": "VARCHAR DEFAULT ''",
            "multi_day_days": "INTEGER DEFAULT 1",
            "ride_notes": "VARCHAR DEFAULT ''",
            "driver_preference": "VARCHAR DEFAULT 'Best available'",
            "emergency_contact": "VARCHAR DEFAULT ''",
            "pickup_latitude": "FLOAT",
            "pickup_longitude": "FLOAT",
            "user_id": "INTEGER",
        },
    }

    with engine.begin() as connection:
        for table, columns in migrations.items():
            if table not in inspector.get_table_names():
                continue

            existing_columns = {column["name"] for column in inspector.get_columns(table)}
            for column_name, column_type in columns.items():
                if column_name not in existing_columns:
                    connection.execute(text(f"ALTER TABLE {table} ADD COLUMN {column_name} {column_type}"))


ensure_sqlite_schema()

# 🚀 APP
app = FastAPI()

# 🌐 CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 🔗 ROUTES
app.include_router(auth.router)
app.include_router(drivers.router)
app.include_router(bookings.router)
app.include_router(admin.router)


FRONTEND_DIR = Path(__file__).resolve().parent / "frontend"
app.mount("/assets", StaticFiles(directory=FRONTEND_DIR), name="assets")


@app.get("/")
def home():
    return FileResponse(FRONTEND_DIR / "index.html")


@app.get("/user-dashboard")
def user_dashboard():
    return FileResponse(FRONTEND_DIR / "user-dashboard.html")


@app.get("/{page_name}.html")
def frontend_page(page_name: str):
    page = FRONTEND_DIR / f"{page_name}.html"
    if page.exists():
        return FileResponse(page)
    return RedirectResponse("/")


@app.get("/{asset_path:path}")
def frontend_asset(asset_path: str):
    asset = FRONTEND_DIR / asset_path
    if asset.exists() and asset.is_file():
        return FileResponse(asset)
    return RedirectResponse("/")
