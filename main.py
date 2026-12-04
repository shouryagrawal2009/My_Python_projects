import mysql.connector as sql
import pandas as pd
import matplotlib.pyplot as plt
from datetime import date

# ------------------ CONNECT TO DATABASE ------------------
conn = sql.connect(
    host="localhost",
    user="root",
    passwd="1234",
    database="tour_travels"
)
c1 = conn.cursor(buffered=True)

if conn.is_connected():
    print("Connected to MySQL Database Successfully")


def add_package():
    destination = input("Enter destination: ")
    days = int(input("Enter number of days: "))
    price = float(input("Enter price per person: "))
    seats = int(input("Enter number of seats: "))

    c1.execute(
        "INSERT INTO packages (destination, days, price, seats) "
        "VALUES (%s, %s, %s, %s)",
        (destination, days, price, seats)
    )
    conn.commit()
    print("Package added successfully!")


def add_customer():
    name = input("Enter customer name: ")
    phone = int(input("Enter phone number: "))

    c1.execute(
        "INSERT INTO customers (customer_name, phone) VALUES (%s, %s)",
        (name, phone)
    )
    conn.commit()
    print("Customer added successfully!")


def book_tour():
    cid = int(input("Enter Customer ID: "))
    pid = int(input("Enter Package ID: "))
    persons = int(input("Enter number of persons: "))

    c1.execute("SELECT * FROM customers WHERE customer_id=%s", (cid,))
    customer = c1.fetchone()

    c1.execute("SELECT seats FROM packages WHERE package_id=%s", (pid,))
    package = c1.fetchone()

    if customer is None:
        print("Customer not found.")
    elif package is None:
        print("Package not found.")
    elif package[0] < persons:
        print("Not enough seats available.")
    else:
        c1.execute(
            "INSERT INTO bookings (customer_id, package_id, persons, "
            "booking_date, status) VALUES (%s, %s, %s, %s, %s)",
            (cid, pid, persons, str(date.today()), "Booked")
        )
        c1.execute(
            "UPDATE packages SET seats = seats - %s WHERE package_id=%s",
            (persons, pid)
        )
        conn.commit()
        print("Tour booked successfully!")


def cancel_booking():
    bid = int(input("Enter Booking ID: "))

    c1.execute(
        "SELECT package_id, persons FROM bookings "
        "WHERE booking_id=%s AND status='Booked'",
        (bid,)
    )
    record = c1.fetchone()

    if record is None:
        print("No active booking found.")
    else:
        c1.execute(
            "UPDATE bookings SET status='Cancelled' WHERE booking_id=%s",
            (bid,)
        )
        c1.execute(
            "UPDATE packages SET seats = seats + %s WHERE package_id=%s",
            (record[1], record[0])
        )
        conn.commit()
        print("Booking cancelled successfully!")


def view_packages():
    c1.execute("SELECT * FROM packages")
    rows = c1.fetchall()

    if len(rows) == 0:
        print("No records available.")
    else:
        df = pd.DataFrame(
            rows,
            columns=["Package ID", "Destination", "Days", "Price", "Seats"]
        )
        print(df.to_string(index=False))


def tour_chart():
    c1.execute("SELECT COUNT(*) FROM packages")
    packages = c1.fetchone()[0]

    c1.execute("SELECT COUNT(*) FROM customers")
    customers = c1.fetchone()[0]

    c1.execute("SELECT COUNT(*) FROM bookings WHERE status='Booked'")
    booked = c1.fetchone()[0]

    c1.execute("SELECT COUNT(*) FROM bookings WHERE status='Cancelled'")
    cancelled = c1.fetchone()[0]

    c1.execute(
        "SELECT SUM(b.persons * p.price) FROM bookings b "
        "JOIN packages p ON b.package_id = p.package_id "
        "WHERE b.status='Booked'"
    )
    revenue = c1.fetchone()[0]

    if revenue is None:
        revenue = 0

    print("\n----- TOUR STATISTICS -----")
    print("Total Packages:", packages)
    print("Total Customers:", customers)
    print("Active Bookings:", booked)
    print("Cancelled Bookings:", cancelled)
    print("Total Revenue: Rs.", float(revenue))

    categories = ["Packages", "Customers", "Booked", "Cancelled"]
    values = [packages, customers, booked, cancelled]

    plt.figure(figsize=(7, 5))
    plt.bar(categories, values)
    plt.title("Tour & Travels Statistics")
    plt.xlabel("Category")
    plt.ylabel("Count")
    plt.show()


while True:

    print("\n===== TOUR & TRAVELS MANAGEMENT SYSTEM =====")
    print("1. Add Package")
    print("2. Add Customer")
    print("3. Book Tour")
    print("4. Cancel Booking")
    print("5. View Packages")
    print("6. Tour Statistics")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_package()

    elif choice == "2":
        add_customer()

    elif choice == "3":
        book_tour()

    elif choice == "4":
        cancel_booking()

    elif choice == "5":
        view_packages()

    elif choice == "6":
        tour_chart()

    elif choice == "7":
        print("Thank you for using Tour & Travels Management System!")
        conn.close()
        break

    else:
        print("Invalid choice! Please try again.")
