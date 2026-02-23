import mysql.connector

def get_connection():
    con = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Munni@07",
        database="shop"
    )
    return con

#con = get_connection()
#print("Database connected successfully")