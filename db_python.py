import mysql.connector
from mysql.connector import Error

connection = None
cursor = None

try:
    # Connect to MySQL database
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Tanny1007@",
        database="employeedb"
    )

    if connection.is_connected():
        print("Database Connected Successfully!")

        cursor = connection.cursor(buffered=True)

        # ################ Insert new departments ########
        # insert_query = """
        #     INSERT INTO departments
        #     (DepartmentID, DepartmentName, Location)
        #     VALUES (%s, %s, %s)
        # """
        # values = [
        #     (8, "social media", "Mumbai"),
        #     (9, "PR", "PUNE"),
        #     (10, "NGO", "bangalore"),
        #     (11, "Data science", "Bangalore")
        # ]
        # cursor.executemany(insert_query, values)
        # connection.commit()
        # print("Department inserted successfully!")

        # ################ Update row #####################
        # query = "UPDATE employees SET lastName = 'Sharma' WHERE FirstName = 'Rohit'"
        # cursor.execute(query)
        # connection.commit()

        # ################ Delete row #####################
        # query = "DELETE FROM employee_project WHERE EmployeeID = 1"
        # query = "DELETE FROM employees WHERE FirstName = 'Rahul'"
        # cursor.execute(query)
        # connection.commit()

        # ################ Fetch with WHERE ###############
        print("\n--- Departments in Delhi ---")
        cursor.execute("SELECT * FROM departments WHERE location = 'delhi'")
        for data in cursor.fetchall():
            print(data)

        # ################ Order By #######################
        print("\n--- Departments Ordered by Name ---")
        cursor.execute("SELECT * FROM departments ORDER BY DepartmentName ASC")
        for row in cursor.fetchall():
            print(row)

        # ################ Join ###########################
        print("\n--- Employees & Their Departments (INNER JOIN) ---")
        join_query = """
            SELECT employees.EmployeeID, employees.FirstName, employees.LastName, 
                   departments.DepartmentName, departments.Location
            FROM employees
            INNER JOIN departments ON employees.DepartmentID = departments.DepartmentID
        """
        cursor.execute(join_query)
        for row in cursor.fetchall():
            print(row)

        # ################ Display all tables #############
        cursor.execute("SHOW TABLES")
        tables = cursor.fetchall()

        for table in tables:
            table_name = table[0]
            print("\n", table_name)

            # Display all records from each table
            cursor.execute(f"SELECT * FROM `{table_name}`")

            # Get column names
            columns = [col[0] for col in cursor.description]
            print(" | ".join(columns))
            print("-" * 60)

            # Get all records
            rows = cursor.fetchall()
            for row in rows:
                print(" | ".join(str(value) for value in row))

            if not rows:
                print("No data found!")

except Error as e:
    print(f"Error occurred - {e}")

finally:
    if cursor is not None:
        cursor.close()

    if connection is not None and connection.is_connected():
        connection.close()
        print("\nDatabase Connection Closed!")