import pandas as pd
import mysql.connector

# ===================== 1. MYSQL CONNECTION =====================
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="admin",
    database="ola_project"
)
cursor = conn.cursor()

# ===================== 2. READ EXCEL =====================
df = pd.read_excel("OLA_DataSet.xlsx")

# ===================== 3. RENAME EXCEL COLUMNS =====================
df = df.rename(columns={
    "Booking ID": "booking_id",
    "Booking Date": "booking_date",
    "Ride Year": "ride_year",
    "Ride Day": "ride_day",
    "Ride Month": "ride_month",
    "Time": "time",
    "Booking Status": "booking_status",
    "Customer ID": "customer_id",
    "Vehicle Type": "vehicle_type",
    "Pickup Location": "pickup_location",
    "Drop Location": "drop_location",
    "V_TAT": "v_tat",
    "C_TAT": "c_tat",
    "Cancelled by Customer": "cancelled_by_customer",
    "Cancelled by Driver": "cancelled_by_driver",
    "Incomplete Rides": "incomplete_rides",
    "Incomplete Rides Reason": "incomplete_rides_reason",
    "Ride Distance": "ride_distance",
    "Booking Value": "booking_value",
    "Payment Method": "payment_method",
    "Customer Rating": "customer_rating",
    "Driver Rating": "driver_rating"
})

# ===================== 4. HANDLE DATE & NULL =====================
df["booking_date"] = pd.to_datetime(df["booking_date"], errors="coerce").dt.date
df = df.where(pd.notnull(df), None)

# ===================== 5. FORCE COLUMN ORDER =====================
columns = [
    "booking_id", "booking_date", "ride_year", "ride_day", "ride_month", "time",
    "booking_status", "customer_id", "vehicle_type", "pickup_location", "drop_location",
    "v_tat", "c_tat", "cancelled_by_customer", "cancelled_by_driver",
    "incomplete_rides", "incomplete_rides_reason",
    "ride_distance", "booking_value", "payment_method",
    "customer_rating", "driver_rating"
]

df = df[columns]

# ===================== 6. INSERT QUERY =====================
sql = """
INSERT INTO ola_rides (
booking_id, booking_date, ride_year, ride_day, ride_month, time,
booking_status, customer_id, vehicle_type, pickup_location, drop_location,
v_tat, c_tat, cancelled_by_customer, cancelled_by_driver,
incomplete_rides, incomplete_rides_reason,
ride_distance, booking_value, payment_method,
customer_rating, driver_rating
)
VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
"""

# ===================== 7. INSERT WITH PROGRESS =====================
batch_size = 1000
total_rows = len(df)
inserted = 0

for i in range(0, total_rows, batch_size):
    batch = df.iloc[i:i + batch_size]
    data = [tuple(row[col] for col in columns) for _, row in batch.iterrows()]
    cursor.executemany(sql, data)
    conn.commit()

    inserted += len(batch)
    print(f"✅ {inserted}/{total_rows} rows inserted")

# ===================== 8. CLOSE CONNECTION =====================
cursor.close()
conn.close()

print("🎉 ALL DATA INSERTED SUCCESSFULLY")
