import mysql.connector as mydbconnection
from mysql.connector import Error

def connect():
    conn = None

    try:
        # Establish Connection
        conn = mydbconnection.connect(
            database='usersdb',
            user='root',
            password='Shanloow25'
        )
        print("Connected to SQL DB")

        # query and values

        mySql_insert_query = """INSERT INTO Laptop (Id, Name, Price, Purchase_date) 
                           VALUES (%s, %s, %s, %s) """

        records_to_insert = [
            (4, 'HP Pavilion Power', 1999, '2019-01-11'),
            (5, 'MSI WS75 9TL-496', 5799, '2019-02-27'),
            (6, 'Microsoft Surface', 2330, '2019-07-23')]




        # Execute query
        cursor = conn.cursor()

        cursor.executemany(mySql_insert_query, records_to_insert)
        conn.commit()
        print(f"{cursor.rowcount}: Records Inserted Successfully")

        # Collect results


    except Error as e:
        print(f'Error: {e}')



    finally:
        # Close connection
        if conn is not None and conn.is_connected():
            conn.close()
            print("SQL DB Connection closed successfully")

if __name__ == '__main__':
    connect()