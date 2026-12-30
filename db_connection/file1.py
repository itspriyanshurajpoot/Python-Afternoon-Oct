import mysql.connector as mcn

def createConnection():
    try:
        connection = mcn.connect(
            host="localhost",
            user="root",
            password="priyanshu",
            database="class_db"
        )

        print("Connection establish successfully")
        return connection
    except Exception as e:
        print(f"{e}")


def createTable():
    connection = createConnection()
    cursor = connection.cursor()
    query = """
        CREATE TABLE Student (
            student_id INT PRIMARY KEY AUTO_INCREMENT,
            name VARCHAR(100) NOT NULL,
            age INT
        )
    """

    cursor.execute(query)
    connection.commit()
    print("Table created successfully...")


def insertData():
    name = input("Enter your name : ")
    age = int(input("Enter your age : "))
    query = """
        INSERT INTO Student (name, age)
        VALUES
        (%s, %s)
    """

    connection = createConnection()
    cursor = connection.cursor()
    cursor.execute(query, (name, age))
    rows = cursor.rowcount
    print(f"{rows} inserted...")
    connection.commit()
    connection.close()


def updateData():
    student_id = int(input("Enter the student id"))
    name = input("Enter the name")
    age = int(input("Enter the age : "))
    connection = createConnection()
    cursor = connection.cursor()

    query = """
    UPDATE STUDENT
    SET name=%s, age=%s
    WHERE student_id=%s
    """

    cursor.execute(query, (name, age, student_id))
    rows = cursor.rowcount
    print(f"{rows} updated...")
    connection.commit()
    connection.close()

def selectData():
    query = "select * from student"
    connection = createConnection()
    cursor = connection.cursor()
    cursor.execute(query)
    data = cursor.fetchall()
    print(data)
    connection.commit()
    connection.close()