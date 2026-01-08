CREATE DATABASE ola_project;
USE ola_project;

-- Table creation
CREATE TABLE ola_rides (
booking_id VARCHAR(50) PRIMARY KEY,
booking_date DATE,
ride_year VARCHAR(20),
ride_day VARCHAR(20),
ride_month VARCHAR(20),
time VARCHAR(30),
booking_status VARCHAR(20),
customer_id VARCHAR(50),
vehicle_type VARCHAR(30),
pickup_location TEXT,
drop_location TEXT,
v_tat INT, 
c_tat INT,
cancelled_by_customer TEXT,
cancelled_by_driver TEXT,
incomplete_rides TEXT,
incomplete_rides_reason TEXT,
ride_distance FLOAT,
booking_value FLOAT,
payment_method VARCHAR(20),
customer_rating FLOAT,
driver_rating FLOAT
);

SELECT * FROM ola_rides;
SELECT count(*) FROM OLA_RIDES;

-- Successful bookings
SELECT * FROM ola_rides WHERE booking_status='Success';

-- Avg ride distance per vehicle
SELECT vehicle_type, AVG(ride_distance) AS avg_distance
FROM ola_rides GROUP BY vehicle_type;

-- Total customer cancellations
SELECT COUNT(*) FROM ola_rides
WHERE booking_status='Canceled by Driver' OR booking_status='Canceled by Customer';

-- Top 5 customers
SELECT customer_id, COUNT(*) AS total_rides
FROM ola_rides GROUP BY customer_id
ORDER BY total_rides DESC LIMIT 5;

-- Max & Min driver rating (Prime Sedan)
SELECT MAX(driver_rating), MIN(driver_rating)
FROM ola_rides WHERE vehicle_type='Prime Sedan';

-- UPI payments
SELECT * FROM ola_rides WHERE payment_method='UPI';

-- Avg customer rating per vehicle
SELECT vehicle_type, AVG(customer_rating)
FROM ola_rides GROUP BY vehicle_type;

-- Total booking value (Completed)
SELECT SUM(booking_value) FROM ola_rides
WHERE booking_status='Success';

-- Incomplete rides
SELECT * FROM ola_rides WHERE booking_status != 'Success';

-- Incomplete rides count
SELECT count(*) FROM ola_rides WHERE booking_status != 'Success';



