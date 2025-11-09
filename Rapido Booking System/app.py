import streamlit as st
import mysql.connector
import pandas as pd

# Page config
st.set_page_config(page_title="Rapido Booking System", page_icon="🚗", layout="wide")

# Database connection
@st.cache_resource
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Simba@2717",
        database="rapidosystem"
    )

con = get_connection()

# Functions
def add_driver(name, vehicleno, phone):
    cursor = con.cursor()
    sql = "INSERT INTO drivers (name, vehicleno, phone) VALUES (%s, %s, %s)"
    cursor.execute(sql, (name, vehicleno, phone))
    con.commit()
    cursor.close()

def add_customer(name, phone):
    cursor = con.cursor()
    sql = "INSERT INTO customers (name, phone) VALUES (%s, %s)"
    cursor.execute(sql, (name, phone))
    con.commit()
    cursor.close()

def book_ride(customerid, driverid, pickuplocation, droplocation, fare):
    cursor = con.cursor()
    sql = """INSERT INTO bookings (customerid, driverid, pickuplocation, droplocation, fare, status)
             VALUES (%s, %s, %s, %s, %s, 'Pending')"""
    cursor.execute(sql, (customerid, driverid, pickuplocation, droplocation, fare))
    con.commit()
    cursor.close()

def get_bookings():
    cursor = con.cursor()
    sql = """SELECT b.bookingid, c.name AS customer, d.name AS driver,
                    b.pickuplocation, b.droplocation, b.fare, b.status
             FROM bookings b
             JOIN customers c ON b.customerid = c.customerid
             JOIN drivers d ON b.driverid = d.driverid"""
    cursor.execute(sql)
    rows = cursor.fetchall()
    cursor.close()
    return rows

def get_customers():
    cursor = con.cursor()
    cursor.execute("SELECT customerid, name, phone FROM customers")
    rows = cursor.fetchall()
    cursor.close()
    return rows

def get_drivers():
    cursor = con.cursor()
    cursor.execute("SELECT driverid, name, vehicleno, phone FROM drivers")
    rows = cursor.fetchall()
    cursor.close()
    return rows

def update_booking_status(bookingid, status):
    cursor = con.cursor()
    sql = "UPDATE bookings SET status = %s WHERE bookingid = %s"
    cursor.execute(sql, (status, bookingid))
    con.commit()
    cursor.close()

def delete_booking(bookingid):
    cursor = con.cursor()
    sql = "DELETE FROM bookings WHERE bookingid = %s"
    cursor.execute(sql, (bookingid,))
    con.commit()
    cursor.close()

# Main UI
st.title("🚗 Rapido Booking System")
st.markdown("---")

# Sidebar menu
menu = st.sidebar.radio("Navigation", 
                        ["View Bookings", "Book a Ride", "Add Driver", "Add Customer", "Manage Bookings"])

# View Bookings
if menu == "View Bookings":
    st.header("📋 All Bookings")
    bookings = get_bookings()
    if bookings:
        df = pd.DataFrame(bookings, columns=["Booking ID", "Customer", "Driver", "Pickup", "Drop", "Fare", "Status"])
        st.dataframe(df, use_container_width=True)
    else:
        st.info("No bookings found.")

# Book a Ride
elif menu == "Book a Ride":
    st.header("🚖 Book a New Ride")
    
    col1, col2 = st.columns(2)
    
    with col1:
        customers = get_customers()
        customer_dict = {f"{c[1]} ({c[0]})": c[0] for c in customers}
        selected_customer = st.selectbox("Select Customer", list(customer_dict.keys()))
        pickuplocation = st.text_input("Pickup Location")
        fare = st.number_input("Fare (₹)", min_value=0.0, step=10.0)
    
    with col2:
        drivers = get_drivers()
        driver_dict = {f"{d[1]} - {d[2]} ({d[0]})": d[0] for d in drivers}
        selected_driver = st.selectbox("Select Driver", list(driver_dict.keys()))
        droplocation = st.text_input("Drop Location")
    
    if st.button("Book Ride", type="primary"):
        if pickuplocation and droplocation:
            book_ride(customer_dict[selected_customer], driver_dict[selected_driver], 
                     pickuplocation, droplocation, fare)
            st.success("✅ Ride booked successfully!")
            st.rerun()
        else:
            st.error("Please fill all fields.")

# Add Driver
elif menu == "Add Driver":
    st.header("👨‍✈️ Add New Driver")
    
    name = st.text_input("Driver Name")
    vehicleno = st.text_input("Vehicle Number")
    phone = st.text_input("Phone Number")
    
    if st.button("Add Driver", type="primary"):
        if name and vehicleno and phone:
            add_driver(name, vehicleno, phone)
            st.success("✅ Driver added successfully!")
        else:
            st.error("Please fill all fields.")

# Add Customer
elif menu == "Add Customer":
    st.header("👤 Add New Customer")
    
    name = st.text_input("Customer Name")
    phone = st.text_input("Phone Number")
    
    if st.button("Add Customer", type="primary"):
        if name and phone:
            add_customer(name, phone)
            st.success("✅ Customer added successfully!")
        else:
            st.error("Please fill all fields.")

# Manage Bookings
elif menu == "Manage Bookings":
    st.header("⚙️ Manage Bookings")
    
    bookings = get_bookings()
    if bookings:
        df = pd.DataFrame(bookings, columns=["Booking ID", "Customer", "Driver", "Pickup", "Drop", "Fare", "Status"])
        st.dataframe(df, use_container_width=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Update Status")
            booking_id = st.number_input("Booking ID", min_value=1, step=1)
            new_status = st.selectbox("New Status", ["Pending", "Completed", "Cancelled"])
            if st.button("Update Status"):
                update_booking_status(booking_id, new_status)
                st.success("✅ Status updated!")
                st.rerun()
        
        with col2:
            st.subheader("Delete Booking")
            delete_id = st.number_input("Booking ID to Delete", min_value=1, step=1)
            if st.button("Delete Booking", type="secondary"):
                delete_booking(delete_id)
                st.success("✅ Booking deleted!")
                st.rerun()
    else:
        st.info("No bookings to manage.")