# Import library
import mysql.connector as mydbconnection
from mysql.connector import Error


def connect():
    # Establish connection
    conn = None

    try:
        # Establish connection
        conn = mydbconnection.connect(
            database='classicmodels',
            username='root',
            password='Shanloow25'
        )

        # Perform SQL operation
        # Return results (get results from SQL)
        if conn.is_connected():
            print('Connected to MYSQL DB')

    except Error as e:
        print(f'Error: {e}')
    
    finally: # whether operation failed or not (always runs)
        # Close our connection
        if conn is not None and conn.is_connected():
            conn.close()


# Module if state
if __name__ == '__main__':
    connect()