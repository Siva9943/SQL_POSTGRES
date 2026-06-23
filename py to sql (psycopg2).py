import psycopg2

# Establish a connection to the PostgreSQL database
def fetch_data():
    conn = psycopg2.connect(
        dbname="sql_intro",
        user="postgres",
        
        password="M@dysakthi41",
        host="localhost",
        port="5432"
    )

    # Create a cursor object using the connection
    cur = conn.cursor()

    # Execute a query
    cur.execute("SELECT * FROM employee_details")

    # Fetch the results
    results = cur.fetchall()

    # Print the results
    for row in results:
        print(row)



# Commit and close the connection
# conn.commit()
# conn.close()

def table_creation():
    mydb = psycopg2.connect(
            dbname="sql_intro",
            user="postgres",
            password="M@dysakthi41",
            host="localhost",
            port="5432"
        )

    mycursor = mydb.cursor()

    mycursor.execute("CREATE TABLE custom (name VARCHAR(255), address VARCHAR(255))")
    mydb.commit()
    print("table created")

# table_creation()

def insert_data():
    mydb = psycopg2.connect(
    dbname="sql_intro",
    user="postgres",
    password="M@dysakthi41",
    host="localhost",
    port="5432"
)
    mycursor = mydb.cursor()
    # a = input("enter your name")

    sql = "INSERT INTO custom (name, address) VALUES (%s, %s)"
    val = ("John", "Highway 21")
    mycursor.execute(sql, val)
    #mycursor.execute("INSERT INTO customers (name, address) VALUES (%s, %s)",
    # ("John", "Highway 21"))

    mydb.commit()
    print("data inserted")

# insert_data()

def insert_multi_data():
    mydb = psycopg2.connect(
    dbname="sql_intro",
    user="postgres",
    password="M@dysakthi41",
    host="localhost",
    port="5432"
)
    mycursor = mydb.cursor()

    sql = "INSERT INTO custom (name, address) VALUES (%s, %s)"
    val = [
  ('Peter', 'Lowstreet 4'),
  ('Amy', 'Apple st 652'),
  ('Hannah', 'Mountain 21'),
  ('Michael', 'Valley 345'),
  ('Sandy', 'Ocean blvd 2'),
  ('Betty', 'Green Grass 1'),
  ('Richard', 'Sky st 331'),
  ('Susan', 'One way 98'),
  ('Vicky', 'Yellow Garden 2'),
  ('Ben', 'Park Lane 38'),
  ('William', 'Central st 954'),
  ('Chuck', 'Main Road 989'),
  ('Viola', 'Sideway 1633')
]

    mycursor.executemany(sql, val)

    mydb.commit()

insert_multi_data()

def fetchone_data():
    mydb = psycopg2.connect(
    dbname="sql_intro",
    user="postgres",
    password="M@dysakthi41",
    host="localhost",
    port="5432"
)
    mycursor = mydb.cursor()

    mycursor.execute("SELECT * FROM custom")

    myresult = mycursor.fetchone()

    print(myresult)

# fetchone_data()

def update_data():
    mydb = psycopg2.connect(
    dbname="sql_intro",
    user="postgres",
    password="M@dysakthi41",
    host="localhost",
    port="5432"
)
    mycursor = mydb.cursor()
    query = "update custom set name='jersery' where name = 'John' "
    #query = "UPDATE customers SET address = 'Canyon 123' WHERE address = 'One way 98"

    mycursor.execute(query)

    # myresult = mycursor.fetchone()
    mydb.commit()

    print("data updated")

update_data()