import mysql.connector

# Connect to MySQL database
con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Simba@2717",
    database="rapidosystem"
)
cursor = con.cursor()

# Add new driver
def add_driver():
    name = input("Enter driver name: ")
    vehicleno = input("Enter vehicle number: ")
    phone = input("Enter phone number: ")
    sql = "INSERT INTO drivers (name, vehicleno, phone) VALUES (%s, %s, %s)"
    cursor.execute(sql, (name, vehicleno, phone))
    con.commit()
    print("Driver added successfully.\n")

# Add new customer
def add_customer():
    name = input("Enter customer name: ")
    phone = input("Enter phone number: ")
    sql = "INSERT INTO customers (name, phone) VALUES (%s, %s)"
    cursor.execute(sql, (name, phone))
    con.commit()
    print("Customer added successfully.\n")

# Book a ride
def book_ride():
    customerid = int(input("Enter customer ID: "))
    driverid = int(input("Enter driver ID: "))
    pickuplocation = input("Enter pickup location: ")
    droplocation = input("Enter drop location: ")
    fare = float(input("Enter fare: "))
    sql = """INSERT INTO bookings (customerid, driverid, pickuplocation, droplocation, fare, status)
             VALUES (%s, %s, %s, %s, %s, 'Pending')"""
    cursor.execute(sql, (customerid, driverid, pickuplocation, droplocation, fare))
    con.commit()
    print("Ride booked successfully.\n")

# View all bookings
def view_bookings():
    sql = """SELECT b.bookingid, c.name AS customer, d.name AS driver,
                    b.pickuplocation, b.droplocation, b.fare, b.status
             FROM bookings b
             JOIN customers c ON b.customerid = c.customerid
             JOIN drivers d ON b.driverid = d.driverid"""
    cursor.execute(sql)
    rows = cursor.fetchall()
    print("BookingID | Customer | Driver | Pickup | Drop | Fare | Status")
    for row in rows:
        print(f"{row[0]} | {row[1]} | {row[2]} | {row[3]} | {row[4]} | {row[5]} | {row[6]}")
    print()

# Update booking status
def update_booking():
    bookingid = int(input("Enter booking ID to update: "))
    status = input("Enter new status (Pending/Completed/Cancelled): ")
    sql = "UPDATE bookings SET status = %s WHERE bookingid = %s"
    cursor.execute(sql, (status, bookingid))
    con.commit()
    print("Booking status updated successfully.\n")

# Delete booking
def delete_booking():
    bookingid = int(input("Enter booking ID to delete: "))
    sql = "DELETE FROM bookings WHERE bookingid = %s"
    cursor.execute(sql, (bookingid,))
    con.commit()
    print("Booking deleted successfully.\n")

# Main menu function
def menu():
    while True:
        print("----- Rapido Booking System -----")
        print("1. Add Driver")
        print("2. Add Customer")
        print("3. Book a Ride")
        print("4. View Bookings")
        print("5. Update Booking Status")
        print("6. Delete Booking")
        print("7. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            add_driver()
        elif choice == '2':
            add_customer()
        elif choice == '3':
            book_ride()
        elif choice == '4':
            view_bookings()
        elif choice == '5':
            update_booking()
        elif choice == '6':
            delete_booking()
        elif choice == '7':
            print("Exiting system. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.\n")

if __name__ == "__main__":
    menu()
    cursor.close()
    con.close()
