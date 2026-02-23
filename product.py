from db_connection import get_connection

def add_product():

    con = get_connection()
    cursor = con.cursor()

    print("---- Add Product ----")

    try:
        pid = int(input("Enter Product ID: "))
        pname = input("Enter Product Name: ")
        price = float(input("Enter Price: "))
        quantity = int(input("Enter Quantity: "))
    except ValueError:
        print("Invalid input! Please enter correct data types.\n")
        return
    
    cursor.execute("SELECT * FROM products WHERE pid=%s", (pid,))
    existing = cursor.fetchone()

    if existing:
        print("Product ID already exists!\n")
        return
    query = "INSERT INTO products VALUES (%s, %s, %s, %s)"

    cursor.execute(query, (pid, pname, price, quantity))

    con.commit()

    print("Product added successfully\n")

    con.close()


def view_products():

    con = get_connection()
    cursor = con.cursor()

    print("---- Product List ----")

    cursor.execute("SELECT * FROM products")

    result = cursor.fetchall()

    for row in result:
        print("ID:", row[0], "Name:", row[1], "Price:", row[2], "Quantity:", row[3])

def update_stock():
    
    con = get_connection()
    cursor = con.cursor()

    print("---- Update Product Stock ----")

    pid = int(input("Enter Product ID: "))
    add_qty = int(input("Enter Quantity to Add: "))

    # Check if product exists
    cursor.execute("SELECT quantity FROM products WHERE pid=%s", (pid,))
    result = cursor.fetchone()

    if result:

        current_qty = result[0]
        new_qty = current_qty + add_qty

        # Update quantity
        cursor.execute(
            "UPDATE products SET quantity=%s WHERE pid=%s",
            (new_qty, pid)
        )

        con.commit()

        print("Stock Updated Successfully")
        print("New Quantity:", new_qty, "\n")

    else:
        print("Product not found\n")
    


"""if __name__ == "__main__":
    add_product()
    view_products()"""