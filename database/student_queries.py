import psycopg2.extras
from database import get_db_connection

def add_student_course(student_id, course_id):
    connect = None
    try:
        connect = get_db_connection()
        cursor = connect.cursor()
        cursor.execute("INSERT INTO student_courses (student_id, course_id) VALUES (%s, %s)", (student_id, course_id))
        connect.commit()
        cursor.close()
    except Exception as e:
        print(e)
        connect.rollback()
    finally:
        if connect:
            connect.close()

def add_student_skill(student_id, skillset_id):
    connect = None
    try:
        connect = get_db_connection()
        cursor = connect.cursor()
        cursor.execute("INSERT INTO student_skills (student_id, skillset_id) VALUES (%s, %s)", (student_id, skillset_id))
        connect.commit()
        cursor.close()
    except Exception as e:
        print(e)
        connect.rollback()
    finally:
        if connect:
            connect.close()

def get_student():
    """ Endpoint to fetch student data"""
    connect = None
    try:
        connect = get_db_connection()
        cursor = connect.cursor(cursor_factory=psycopg2.extras.RealDictCursor)

        # We query the database for first two students
        query = "SELECT first_name, last_name, check_in_time FROM student"
        cursor.execute(query)
        student_data_in_row = cursor.fetchall()
        cursor.close()

    except Exception as e:
        print(e)
        student_data_in_row = []

    finally:
        if connect:
            connect.close()

        # Turn the database rows into a dictionary to convert them to JSON using Flask
    
    return student_data_in_row


 