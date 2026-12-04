import mysql.connector
from mysql.connector import Error

connection = None
cursor = None

try:
    # Database Connection
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Tanny1007@",
        database="university_db"
    )

    if connection.is_connected():
        print("Database Connected Successfully!")

        cursor = connection.cursor()

        # 1. INSERT OPERATION
        print("\n========== 1. INSERT OPERATION ==========")

        sql = """
            INSERT INTO Department (dept_id, dept_name ,hod)
            VALUES (%s, %s, %s)
        """

        values = (17, "commerce" , "dr.rajesh"), (18, "bca", "dr.suresh")

        cursor.executemany(sql, values)
        connection.commit()

        print("Data Inserted Successfully!")

        # 2. UPDATE OPERATION
        print("\n========== 2. UPDATE OPERATION ==========")

        cursor.execute("""
            UPDATE Department
            SET dept_name = 'Artificial Intelligence'
            WHERE dept_id = 6
        """)

        connection.commit()

        print("Data Updated Successfully!")

        # 3. DELETE OPERATION
        print("\n========== 3. DELETE OPERATION ==========")

        cursor.execute("""
            DELETE FROM Department
            WHERE dept_id = 17
        """)

        connection.commit()

        print("Data Deleted Successfully!")

        # 4. FETCH ALL OPERATION
        print("\n========== 4. FETCH ALL OPERATION ==========")

        cursor.execute("SELECT * FROM Students")

        for row in cursor.fetchall():
            print(row)

        # 5. GROUP BY OPERATION
        print("\n========== 5. GROUP BY OPERATION ==========")

        cursor.execute("""
            SELECT city, COUNT(*)
            FROM Students
            GROUP BY city
        """)

        for row in cursor.fetchall():
            print(row)

        # 6. ORDER BY OPERATION
        print("\n========== 6. ORDER BY OPERATION ==========")

        cursor.execute("""
            SELECT *
            FROM Students
            ORDER BY student_name ASC
        """)

        for row in cursor.fetchall():
            print(row)

        # 7. INNER JOIN OPERATION
        print("\n========== 7. INNER JOIN OPERATION ==========")

        cursor.execute("""
            SELECT Students.student_name,
                   Department.dept_name
            FROM Students
            INNER JOIN Department
            ON Students.dept_id = Department.dept_id
        """)

        for row in cursor.fetchall():
            print(row)

        # 8. LEFT JOIN OPERATION
        print("\n========== 8. LEFT JOIN OPERATION ==========")

        cursor.execute("""
            SELECT Students.student_name,
                  Department.dept_name
            FROM Students
            LEFT JOIN Department
            ON Students.dept_id = Department.dept_id
        """)

        for row in cursor.fetchall():
            print(row)

        # 9. RIGHT JOIN OPERATION
        print("\n========== 9. RIGHT JOIN OPERATION ==========")

        cursor.execute("""
            SELECT Students.student_name,
                   Department.dept_name
            FROM Students
            RIGHT JOIN Department
            ON Students.dept_id = Department.dept_id
        """)

        for row in cursor.fetchall():
            print(row)

except Error as e:
    print("Error occurred:", e)

    if connection is not None and connection.is_connected():
        connection.rollback()

finally:
    if cursor is not None:
        cursor.close()

    if connection is not None and connection.is_connected():
        connection.close()

    print("\nDatabase Connection Closed!")