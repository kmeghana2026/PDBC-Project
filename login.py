from db_connection import get_connection

def login():

    con = get_connection()
    cursor = con.cursor()

    print("------ LOGIN ------")

    username = input("Enter username: ")
    password = input("Enter password: ")

    query = "SELECT * FROM users WHERE username=%s AND password=%s"

    cursor.execute(query, (username, password))

    result = cursor.fetchone()

    if result:
        print("Login successful\n")
        return True
    else:
        print("Invalid username or password\n")
        return False


#if __name__ == "__main__":
#   login()
