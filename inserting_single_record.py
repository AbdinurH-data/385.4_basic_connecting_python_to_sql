# import library
import mysql.connector as mydbconnection
from mysql.connector import Error


def connect():
    conn = None
    # establish connection
    try:
        conn = mydbconnection.connect(
            database='usersdb',
            user='root',
            password='Shanloow25'
        )
        print("Connected to SQL DB")
        


        # perform sql action
        cursor = conn.cursor()

        # create query
        mySql_insert_query = """INSERT INTO laptop (Id, Name, Price, Purchase_date) 
                           VALUES (16, 'Dell', 10459, '2026-04-28') """

        # Execute query
        cursor.execute(mySql_insert_query)
        print(cursor.rowcount, "Record Inserted Successfully into Laptop Table")

        conn.commit() # commit changes to database
        cursor.close()

    # retrieve result
    except Error as e:
        print(f'Error: {e}')

    finally:
        # close connection
        if conn is not None and conn.is_connected():
            conn.close()
            print('DB connection closed')

if __name__ == '__main__':
    connect()