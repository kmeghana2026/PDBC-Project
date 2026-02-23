from login import login
from billing import generate_bill
from product import add_product, view_products, update_stock

def main():

    if login():

        while True:

            print("===== Retail Shop Management =====")
            print("1. Add Product")
            print("2. View Products")
            print("3. Generate Bill")
            print("4. Update stock")
            print("5. Exit")

            choice = int(input("Enter your choice: "))

            if choice == 1:
                add_product()

            elif choice == 2:
                view_products()

            elif choice == 3:
                generate_bill()
            
            elif choice == 4:
                update_stock()

            elif choice == 5:
                print("Exiting system...")
                break

            else:
                print("Invalid choice\n")

    else:
        print("Access Denied")


if __name__ == "__main__":
    main()