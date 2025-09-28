import mysql.connector 
def connection():
    con=mysql.connector.connect(user="root",password="Vijaya@123",host="localhost",database="quiz1")
    return con
