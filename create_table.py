# before start create usersdb in mysql workbench
# Import library
import mysql.connector as mydbconnection
from mysql.connector import Error


# Establish a connection
def connect():
    conn = None

    try:
        conn = mydbconnection.connect(
            database='usersdb',
            user='root',
            password='Shanloow25'
        )

        print("Connection Established")

        
        query = 'SELECT * FROM laptop'

        # excute query
        cursor = conn.cursor()
        cursor.execute(query)

        records = cursor.fetchall()

        for line in records:
            print(line)


        # Return results (get results from SQL)

    except Error as e:
        print(f'Error: {e}')


    finally:
        if conn.is_connected():
            conn.close()
            print("Connection Closed Successfully")




if __name__ == '__main__':
    connect()