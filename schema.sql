CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    name VARCHAR NOT NULL,
    email VARCHAR UNIQUE NOT NULL,
    phone VARCHAR UNIQUE NOT NULL,
    password VARCHAR NOT NULL,
    role VARCHAR DEFAULT 'user',
    is_verified BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE drivers (
    id SERIAL PRIMARY KEY,
    name VARCHAR NOT NULL,
    email VARCHAR UNIQUE NOT NULL,
    phone VARCHAR UNIQUE,
    password VARCHAR NOT NULL,
    experience INTEGER DEFAULT 0,
    city VARCHAR DEFAULT 'Ludhiana',
    vehicle_type VARCHAR DEFAULT 'Sedan',
    car_model VARCHAR DEFAULT 'DriverBuddy Car',
    vehicle_number VARCHAR DEFAULT '',
    license_number VARCHAR DEFAULT '',
    service_type VARCHAR DEFAULT 'All Services',
    status VARCHAR DEFAULT 'approved',
    latitude FLOAT DEFAULT 30.9010,
    longitude FLOAT DEFAULT 75.8573,
    is_verified BOOLEAN DEFAULT TRUE,
    is_available BOOLEAN DEFAULT TRUE
);

CREATE TABLE vehicles (
    id SERIAL PRIMARY KEY,
    driver_id INTEGER NOT NULL REFERENCES drivers(id),
    make VARCHAR DEFAULT '',
    model VARCHAR DEFAULT '',
    vehicle_type VARCHAR DEFAULT 'Sedan',
    registration_number VARCHAR UNIQUE,
    status VARCHAR DEFAULT 'active',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE bookings (
    id SERIAL PRIMARY KEY,
    customer_name VARCHAR,
    customer_email VARCHAR,
    customer_phone VARCHAR,
    pickup_location VARCHAR NOT NULL,
    drop_location VARCHAR NOT NULL,
    service_type VARCHAR DEFAULT 'Book Ride',
    ride_type VARCHAR DEFAULT 'Book Ride',
    car_type VARCHAR DEFAULT 'Sedan',
    car_model VARCHAR DEFAULT '',
    vehicle_number VARCHAR DEFAULT '',
    service_date VARCHAR DEFAULT '',
    start_time VARCHAR DEFAULT '',
    end_time VARCHAR DEFAULT '',
    multi_day_days INTEGER DEFAULT 1,
    ride_notes VARCHAR DEFAULT '',
    driver_preference VARCHAR DEFAULT 'Best available',
    emergency_contact VARCHAR DEFAULT '',
    pickup_latitude FLOAT,
    pickup_longitude FLOAT,
    status VARCHAR DEFAULT 'Pending',
    user_id INTEGER REFERENCES users(id),
    driver_id INTEGER REFERENCES drivers(id),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE payments (
    id SERIAL PRIMARY KEY,
    booking_id INTEGER NOT NULL REFERENCES bookings(id),
    user_id INTEGER NOT NULL REFERENCES users(id),
    amount FLOAT DEFAULT 0,
    currency VARCHAR DEFAULT 'INR',
    status VARCHAR DEFAULT 'pending',
    method VARCHAR DEFAULT 'wallet',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE notifications (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    booking_id INTEGER REFERENCES bookings(id),
    title VARCHAR,
    message VARCHAR,
    status VARCHAR DEFAULT 'unread',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
