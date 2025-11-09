CREATE DATABASE rapidosystem;
USE rapidosystem;

CREATE TABLE drivers (
    driverid INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50),
    vehicleno VARCHAR(20),
    phone VARCHAR(15),
    status VARCHAR(10) DEFAULT 'Available'
);

CREATE TABLE customers (
    customerid INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50),
    phone VARCHAR(15)
);

CREATE TABLE bookings (
    bookingid INT AUTO_INCREMENT PRIMARY KEY,
    customerid INT,
    driverid INT,
    pickuplocation VARCHAR(100),
    droplocation VARCHAR(100),
    fare DECIMAL(10, 2),
    status VARCHAR(20) DEFAULT 'Pending',
    FOREIGN KEY (customerid) REFERENCES customers(customerid),
    FOREIGN KEY (driverid) REFERENCES drivers(driverid)
);

INSERT INTO customers (name, phone) VALUES ('Ram', '1234877890');

INSERT INTO drivers (name, vehicleno, phone) VALUES ('Vinod', 'MH14 5754', '976123468');

INSERT INTO bookings (customerid, driverid, pickuplocation, droplocation, fare, status)
VALUES (1, 1, 'Pune', 'Mumbai', 3000.00, 'Pending');

SELECT b.bookingid, c.name AS customer, d.name AS driver, b.pickuplocation, b.droplocation, b.fare, b.status
FROM bookings b
JOIN customers c ON b.customerid = c.customerid
JOIN drivers d ON b.driverid = d.driverid;

UPDATE bookings SET status = 'Completed' WHERE bookingid = 1;

DELETE FROM bookings WHERE bookingid = 1;






