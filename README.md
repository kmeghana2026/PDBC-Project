*🛒 Retail Shop Management System (Python + MySQL)*

**📌 Project Overview**

This is a command-line based Retail Shop Management System developed using Python and MySQL.
The system helps manage products, generate multi-product bills, update stock, and handle payments efficiently.

The project demonstrates database connectivity, normalization, foreign key relationships, and modular programming structure.

**🚀 Features**

🔐 User Login Authentication

➕ Add New Products

📦 View Product List

🔄 Update Product Stock

🧾 Multi-Product Billing System

💳 Payment Method Selection (Cash / UPI / Card)

🔗 One-to-Many Relationship (sales & sale_items)

🛡 Exception Handling

🔎 Duplicate Product ID Validation

🗄 Foreign Key Constraints for Data Integrity

🗄 Database Design

# Tables Used:

1. products – Stores product details

2. users – Stores login credentials

3. sales – Stores bill header (total amount, date, payment method)

4. sale_items – Stores individual products inside each bill

The project implements proper database normalization and a one-to-many relationship between sales and sale_items.

**🛠 Technologies Used**

1. Python 3

2. MySQL

3. mysql-connector-python

**📂 Project Structure**

Retail-Shop-Management-System/
│
├── db_connection.py
├── login.py
├── product.py
├── billing.py
├── main.py
└── README.md

# ▶ How to Run the Project
1️⃣ Install Required Package

pip install mysql-connector-python
2️⃣ Create Database

Run the provided SQL script in MySQL to create:

shop database

products table

users table

sales table

sale_items table

3️⃣ Run the Project
python main.py


**🎓 Learning Outcomes**

1. Database Connectivity using Python

2. CRUD Operations

3. Foreign Key Implementation

4. One-to-Many Relationship Design

5. Transaction Handling using commit()

6. Exception Handling

7. Modular Programming