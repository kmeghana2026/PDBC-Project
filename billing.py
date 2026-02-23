from db_connection import get_connection
from datetime import date

def generate_bill():

    con = get_connection()
    cursor = con.cursor()

    print("---- Generate Bill ----")

    grand_total = 0
    cart = []

    while True:

        pid = int(input("Enter Product ID: "))
        qty = int(input("Enter Quantity: "))

        cursor.execute(
            "SELECT pname, price, quantity FROM products WHERE pid=%s",
            (pid,)
        )

        result = cursor.fetchone()

        if result:

            pname, price, stock = result

            if stock >= qty:

                total = price * qty
                grand_total += total

                cart.append((pid, qty, price))

                cursor.execute(
                    "UPDATE products SET quantity = quantity - %s WHERE pid = %s",
                    (qty, pid)
                )

                print(f"{pname} added. Item Total: {total}")

            else:
                print("Not enough stock")

        else:
            print("Product not found")

        more = input("Add more products? (y/n): ")

        if more.lower() != 'y':
            break

    print("\nSelect Payment Method:")
    print("1. Cash")
    print("2. UPI")
    print("3. Card")

    choice = input("Enter choice: ")

    if choice == "1":
        payment = "Cash"
    elif choice == "2":
        payment = "UPI"
    else:
        payment = "Card"

    # Insert into sales table
    cursor.execute(
        "INSERT INTO sales(total_amount, sale_date, payment_method) VALUES (%s,%s,%s)",
        (grand_total, date.today(), payment)
    )

    sale_id = cursor.lastrowid

    # Insert each product into sale_items
    for item in cart:
        cursor.execute(
            "INSERT INTO sale_items(sale_id, product_id, quantity, price) VALUES (%s,%s,%s,%s)",
            (sale_id, item[0], item[1], item[2])
        )

    con.commit()

    print("\n===== Final Bill =====")
    print("Bill No:", sale_id)
    print("Grand Total:", grand_total)
    print("Payment:", payment)
    print("Payment successfull")
    print("======================\n")