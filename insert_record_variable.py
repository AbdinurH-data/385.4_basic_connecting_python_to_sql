import mysql.connector as mydbconnection
from mysql.connector import Error


def connect(id, name, price, purchase_date):
    conn = None

    
    try:
        # Establish connection
        conn = mydbconnection.connect(
            database='usersdb',
            user='root',
            password='Shanloow25'
        )

        print("Connected to SQL DB")

        cursor = conn.cursor()

        mySql_insert_query = """INSERT INTO Laptop (Id, Name, Price, Purchase_date)VALUES (%s, %s, %s, %s) """
        
        record = (id, name, price, purchase_date) # putting values in tuple for insertion into query
        
        # excute query
        cursor.execute(mySql_insert_query, record)
        conn.commit()
        print('Records Successfully added to laptop table')
        # retrieve result



    except Error as e:
        print(f'Error: {e}')

    finally:
        # close connnection
        if conn is not None and conn.is_connected():
            conn.close()
            print("DB Connection Closed")

if __name__ == '__main__':
    connect(23, 'Dell', 2000, '2026-01-01')
    connect(25, 'HP', 500, '2020-01-01')