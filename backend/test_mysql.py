from database import get_connection


conn = get_connection()


print("MySQL connection success")


conn.close()
