import mysql.connector

try:
    # 1. Connect to the MySQL server
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Tanny1007@"
    )
    mycursor = mydb.cursor()

    # 2. Create and select the 'college' database
    mycursor.execute("CREATE DATABASE IF NOT EXISTS college")
    mycursor.execute("USE college")
    print("Database connected successfully!")

    # 3. Create the 'students' table
    mycursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INT PRIMARY KEY,
        name VARCHAR(50),
        age INT,
        city VARCHAR(50)
    )
    """)
    print("Table created successfully!")

    # 4. Insert student records (INSERT IGNORE prevents errors if run twice)
    sql = "INSERT IGNORE INTO students (id, name, age, city) VALUES (%s, %s, %s, %s)"
    values = [
        (1, "Sawari", 20, "Mumbai"),
        (2, "Siddhi", 21, "Pune"),
        (3, "Aryan", 20, "Navi Mumbai")
    ]

    mycursor.executemany(sql, values)
    mydb.commit()
    print(f"{mycursor.rowcount} records inserted successfully!")

    # 5. Fetch and display the saved records to verify
    mycursor.execute("SELECT * FROM students")
    print("\n--- Students Table ---")
    for row in mycursor.fetchall():
        print(row)

except mysql.connector.Error as err:
    print(f"Database Error: {err}")

finally:
    # 6. Safely close cursor and connection
    if 'mycursor' in locals() and mycursor:
        mycursor.close()
    if 'mydb' in locals() and mydb.is_connected():
        mydb.close()