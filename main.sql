-- Create the database
CREATE DATABASE IF NOT EXISTS tour_travels;
USE tour_travels;

-- Table to store tour packages
CREATE TABLE packages (
    package_id  INT AUTO_INCREMENT PRIMARY KEY,
    destination VARCHAR(50),
    days        INT,
    price       DECIMAL(10,2),
    seats       INT
);

-- Table to store customers
CREATE TABLE customers (
    customer_id   INT AUTO_INCREMENT PRIMARY KEY,
    customer_name VARCHAR(50),
    phone         BIGINT
);

-- Table to store bookings
CREATE TABLE bookings (
    booking_id   INT AUTO_INCREMENT PRIMARY KEY,
    customer_id  INT,
    package_id   INT,
    persons      INT,
    booking_date DATE,
    status       VARCHAR(10),
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
    FOREIGN KEY (package_id) REFERENCES packages(package_id)
);

-- Check the tables
SHOW TABLES;
DESC packages;
DESC customers;
DESC bookings;

-- Useful queries
SELECT * FROM packages;
SELECT * FROM customers;
SELECT * FROM bookings;
SELECT COUNT(*) FROM bookings WHERE status = 'Booked';
SELECT c.customer_name, p.destination, b.persons, b.booking_date
FROM bookings b
JOIN customers c ON b.customer_id = c.customer_id
JOIN packages p ON b.package_id = p.package_id
WHERE b.status = 'Booked';
