create database shop;
use shop;
-- creating product table
CREATE TABLE products (
    pid INT PRIMARY KEY,
    pname VARCHAR(50),
    price DECIMAL(10,2),
    quantity INT
);
-- creating sales table
CREATE TABLE sales (
    sale_id INT PRIMARY KEY AUTO_INCREMENT,
    product_id INT,
    quantity INT,
    total_amount DECIMAL(10,2),
    sale_date DATE,
    FOREIGN KEY (product_id) REFERENCES products(pid)
);
-- creating users tablee
CREATE TABLE users (
    username VARCHAR(50) PRIMARY KEY,
    password VARCHAR(50)
);

--   adding users
INSERT INTO users VALUES ('admin', 'admin123');
-- select * from products;
select* from sales; 
ALTER TABLE sales
ADD COLUMN payment_method VARCHAR(20);

CREATE TABLE sales (
    sale_id INT PRIMARY KEY AUTO_INCREMENT,
    total_amount DECIMAL(10,2),
    sale_date DATE,
    payment_method VARCHAR(20)
);

CREATE TABLE sale_items (
    item_id INT PRIMARY KEY AUTO_INCREMENT,
    sale_id INT,
    product_id INT,
    quantity INT,
    price DECIMAL(10,2),
    FOREIGN KEY (sale_id) REFERENCES sales(sale_id),
    FOREIGN KEY (product_id) REFERENCES products(pid)
);