CREATE TABLE IF NOT EXISTS PRODUCT(
    PRO_ID TEXT PRIMARY KEY,
    PRO_NAME TEXT,
    PRO_PRICE TEXT,
    PRO_COM TEXT
);

INSERT INTO PRODUCT(PRO_ID,PRO_NAME,PRO_PRICE,PRO_COM)
VALUES
    ("101","MOTHER BOARD","3200","15"),
    ("102","KEY BOARD","450","16"),
    ("103","ZIP DRIVE","250","14"),
    ("104","SPEAKER","550","16"),
    ("105","MONITOR","5000","11"),
    ("106","DVD DRIVE","900","12"),
    ("107","CD DRIVE","800","12"),
    ("108","PRINTER","2600","13"),
    ("109","REFILL CARTRIDGE","350","13"),
    ("110","MOUSE","250","12");
SELECT pro_name, pro_price
    FROM PRODUCT
    WHERE pro_price =
    (SELECT MIN(pro_price) FROM PRODUCT);
SELECT pro_name, pro_price
    FROM PRODUCT
    WHERE pro_price =
    (SELECT MAX(pro_price) FROM PRODUCT);






    -- Create the PRODUCTS table if it does not exist
CREATE TABLE IF NOT EXISTS PRODUCTS (
    PRODUCT_ID TEXT,
    PRODUCT_NAME TEXT,
    SUPPLIER_ID TEXT,
    CATEGORY_ID TEXT,
    UNIT_TEXT,
    PRICE_REAL
);

-- Insert sample data into the PRODUCTS table
INSERT INTO PRODUCTS (PRODUCT_ID, PRODUCT_NAME, SUPPLIER_ID, CATEGORY_ID, UNIT_TEXT, PRICE_REAL) VALUES
('1', 'CHAIS', '1', '1', '10 BOXES*20 BAGS', 18),
('2', 'CHANG', '1', '1', '24-12 OZ BOTTLES', 19),
('3', 'ANISEED SYRUP', '1', '2', '12-550 ML BOTTLES', 10),
('4', 'CHEF ANTON SEASONING', '2', '2', '48-6 OZ JARS', 22),
('5', 'CHEF ANTON MIX', '2', '2', '36 BOXES', 21.35);

-- Query to count the number of products
SELECT COUNT(PRODUCT_ID) AS Product_Count
FROM PRODUCTS;

-- Query to find the average price of products
SELECT AVG(PRICE) AS Average_Price
FROM PRODUCTS;

-- Query to find the total price of products
SELECT SUM(PRICE) AS Total_Price
FROM PRODUCTS;





-- Create the NOBEL_WIN table if it does not exist
CREATE TABLE IF NOT EXISTS NOBEL_WIN (
    YEAR INTEGER,
    SUBJECT TEXT,
    WINNER TEXT,
    COUNTRY TEXT,
    CATEGORY TEXT
);

-- Insert sample data into the NOBEL_WIN table
INSERT INTO NOBEL_WIN (YEAR, SUBJECT, WINNER, COUNTRY, CATEGORY) VALUES
(1970, 'PHYSICS', 'HANNES ALFVEN', 'SWEDEN', 'SCIENTIST'),
(1970, 'PHYSICS', 'LOUIS NEEL', 'FRANCE', 'SCIENTIST'),
(1971, 'PHYSICS', 'PAUL', 'FRANCE', 'SCIENTIST'),
(1971, 'CHEMISTRY', 'HAMILTON', 'SWEDEN', 'LINGUIST'),
(1972, 'LITERATURE', 'BERNARD KELSON', 'GERMANY', 'ECONOMIST'),
(1972, 'ECONOMICS', 'JOSEPH', 'RUSSIA', 'ECONOMIST'),
(1973, 'BIOLOGY', 'PHILIPS', 'USA', 'PRIME MINISTER'),
(1980, 'BIOLOGY', 'MARTIN', 'USA', 'PRESIDENT'),
(1981, 'PHYSIOLOGY', 'HANNAH', 'HUNGARY', 'SCIENTIST'),
(1975, 'PHYSICS', 'PETER', 'CHILE', 'SCIENTIST');

-- Select all records from the NOBEL_WIN table where the subject does not start with 'P'
SELECT *
FROM NOBEL_WIN
WHERE SUBJECT NOT LIKE 'P%';







-- Create the DEPARTMENT table if it does not exist
CREATE TABLE IF NOT EXISTS DEPARTMENT (
    EMPLOYEE_ID TEXT,
    NAME TEXT,
    DEPARTMENT_ID TEXT,
    MANAGER_ID TEXT,
    SALARY REAL
);

-- Insert sample data into the DEPARTMENT table
INSERT INTO DEPARTMENT (EMPLOYEE_ID, NAME, DEPARTMENT_ID, MANAGER_ID, SALARY) VALUES
('100', 'STEVEN KING', '90', '100', 24000),
('101', 'NEENA KOCHCAR', '90', '100', 17000),
('102', 'LEX DEHAAN', '90', '102', 9000),
('103', 'BRUCE LEE', '60', '103', 4800),
('104', 'DIANA WILLS', '60', '103', 25000),
('105', 'VALLI PATOR', '50', '100', 4200),
('1973', 'LUV HAMI', '60', '102', 5000),
('106', 'DAVID AUSTIN', '90', '100', 6000);

-- Query to count the number of employees in each department
SELECT department_id AS "Department Code",
    COUNT(*) AS "No of Employees"
FROM DEPARTMENT
GROUP BY department_id;

-- Query to sum the salary of each department
SELECT department_id, SUM(salary)
FROM DEPARTMENT
GROUP BY department_id;

-- Query to count the number of employees and sum the salary in each department
SELECT department_id AS "Department Code",
    COUNT(*) AS "No of Employees",
    SUM(salary) AS "Total Salary"
FROM DEPARTMENT
GROUP BY department_id;

-- Query to sum the salary of employees with a specific manager
SELECT department_id AS "Department Code",
    SUM(salary) AS "Total Salary"
FROM DEPARTMENT
WHERE MANAGER_ID = '103'
GROUP BY department_id;

-- Query to find departments with more than 2 employees
SELECT department_id, COUNT(*) AS "No. of Employees"
FROM DEPARTMENT
GROUP BY department_id
HAVING COUNT(*) > 2;
















CREATE TABLE IF NOT EXISTS Salesman(
  Salesman_id TEXT PRIMARY KEY,
  name TEXT,
  city TEXT,
  Comission TEXT
);
INSERT INTO Salesman(Salesman_id,name,city,Comission)
VALUES
  ("5001","James Hoog","New York","0.15"),
  ("5002","Nail Knite","Paris","0.13"),
  ("5005","Pit Alex","London","0.11"),
  ("5006","Mc Lyon","Paris","0.14"),
  ("5007","Paul Adam","Rome","0.13"),
  ("5003","Lauson Hen","San Jose","0.12");

CREATE TABLE IF NOT EXISTS Customer(
  customer_id TEXT,
  cust_name TEXT PRIMARY KEY,
  city TEXT,
  grade TEXT,
  Salesman_id TEXT
);
INSERT INTO Customer(customer_id,cust_name,city,grade,Salesman_id)
VALUES
  ("3002","nick rimando","new york","100","5001"),
  ("3007","brad davis","new york","200","5001"),
  ("3005","graham zusi","california","200","5002"),
  ("3008","julian green","london","300","5002"),
  ("3004","fabian johnson","paris","300","5006"),
  ("3009","geoff cameron","berlin","100","5003"),
  ("3003","jozy altidor","moscow","200","5007"),
  ("3001","brad guzan","london","","5005");

CREATE TABLE IF NOT EXISTS Orders(
  ord_no TEXT PRIMARY KEY,
  purch_amt TEXT,
  ord_date TEXT,
  customer_id TEXT,
  Salesman_id TEXT
);
INSERT INTO Orders(ord_no,purch_amt,ord_date,customer_id,Salesman_id)
VALUES
  ("70001","150.5","2012-10-05","3005","5002"),
  ("70009","270.65","2012-09-10","3001","5001"),
  ("70002","65.26","2012-10-05","3002","5003"),
  ("70004","110.5","2012-08-17","3009","5007"),
  ("70007","948.5","2012-09-10","3005","5005"),
  ("70005","2400.6","2012-07-27","3007","5006");

-- Queries

-- Matching customers and salesmen by city
SELECT customer.cust_name, salesman.name, salesman.city
FROM Customer
JOIN Salesman ON Customer.city = Salesman.city;

-- Linking customers to their salesmen
SELECT Customer.cust_name, Salesman.name
FROM Customer
JOIN Salesman ON Customer.Salesman_id = Salesman.Salesman_id;

-- Fetching orders where customer's city does not match salesman's city
SELECT Orders.ord_no, Customer.cust_name, Orders.customer_id, Orders.Salesman_id
FROM Orders
JOIN Customer ON Orders.customer_id = Customer.customer_id
JOIN Salesman ON Orders.Salesman_id = Salesman.Salesman_id
WHERE Customer.city <> Salesman.city;

-- Fetching all orders with customer names
SELECT Orders.ord_no, Customer.cust_name
FROM Orders
JOIN Customer ON Orders.customer_id = Customer.customer_id;

-- Customers with grades
SELECT Customer.cust_name AS "Customer", Customer.grade AS "Grade"
FROM Orders
JOIN Salesman ON Orders.Salesman_id = Salesman.Salesman_id
JOIN Customer ON Orders.customer_id = Customer.customer_id
WHERE Customer.grade IS NOT NULL;

-- Customers with salesmen where commission is between 0.12 and 0.14
SELECT Customer.cust_name AS "Customer",
Customer.city AS "City",
Salesman.name AS "Salesman",
Salesman.commission
FROM Customer
JOIN Salesman ON Customer.Salesman_id = Salesman.Salesman_id
WHERE Salesman.commission BETWEEN 0.12 AND 0.14;

-- Calculating commissions for orders where customer grade is 200 or more
SELECT Orders.ord_no, Customer.cust_name, Salesman.commission AS "Commission%",
Orders.purch_amt * Salesman.commission AS "Commission"
FROM Orders
JOIN Salesman ON Orders.Salesman_id = Salesman.Salesman_id
JOIN Customer ON Orders.customer_id = Customer.customer_id
WHERE Customer.grade >= 200;

-- Orders on a specific date
SELECT *
FROM Customer
JOIN Orders ON Customer.customer_id = Orders.customer_id
WHERE Orders.ord_date = '2012-10-05';


















-- Create Restaurant table
CREATE TABLE IF NOT EXISTS Restaurant (
  name TEXT,
  neighborhood TEXT,
  cuisine TEXT,
  review REAL,
  price TEXT,
  health TEXT
);

-- Insert data
INSERT INTO Restaurant (name, neighborhood, cuisine, review, price, health)
VALUES
  ('Peter', 'Brooklyn', 'Steak', 4.4, '$$$$', 'A'),
  ('Jongro', 'Midtown', 'Korean', 3.5, '$$', 'A'),
  ('Pocha', 'Midtown', 'Pizza', 4.0, '$$$', 'B'),
  ('Lighthouse', 'Queens', 'Chinese', 3.9, '$', 'A'),
  ('Minca', 'Downtown', 'American', 4.6, '$$$', ''),
  ('Marea', 'Chinatown', 'Chinese', 3.0, '$$', ''),
  ('Dirty Candy', 'Uptown', 'Italian', 4.9, '$$$$', 'B'),
  ('Di Fara Pizza', 'Brooklyn', 'Pizza', 3.8, '$$', 'A'),
  ('Golden Unicorn', 'Uptown', 'Italian', 3.8, '$$', 'A');

-- 1) Distinct neighborhoods
SELECT DISTINCT neighborhood
FROM Restaurant;

-- 2) Distinct cuisine types
SELECT DISTINCT cuisine
FROM Restaurant;

-- 3) Chinese takeout options
SELECT *
FROM Restaurant
WHERE cuisine = 'Chinese';

-- 4) Restaurants with reviews 4 and above
SELECT *
FROM Restaurant
WHERE review >= 4.0;

-- 5) Italian restaurants with $$ to $$$
SELECT *
FROM Restaurant
WHERE cuisine = 'Italian'
  AND price IN ('$$', '$$$');

-- 6) Restaurants with exactly $$$
SELECT *
FROM Restaurant
WHERE price = '$$$';

-- 7) Restaurant name contains "Candy"
SELECT *
FROM Restaurant
WHERE name LIKE '%Candy%';

-- 8) Restaurants in Midtown, Downtown, or Chinatown
SELECT *
FROM Restaurant
WHERE neighborhood IN ('Midtown', 'Downtown', 'Chinatown');

-- 9) Health grade pending (empty value)
SELECT *
FROM Restaurant
WHERE health = '' OR health IS NULL;

-- 10) Top 4 restaurants based on reviews
SELECT *
FROM Restaurant
ORDER BY review DESC
LIMIT 4;











