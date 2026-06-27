import psycopg2.extras                             
from database import get_db_connection  

def get_course():
    connect = None
    try:
        connect = get_db_connection()
        cursor = connect.cursor(cursor_factory=psycopg2.extras.RealDictCursor)

        # We query the database for first two courses
        query = "SELECT course_name FROM courses"
        cursor.execute(query)
        course_data_in_row = cursor.fetchall()
    
    except Exception as e:
        print(e)
        course_data_in_row = []
    finally:
        if connect:
            connect.close()
    
    return course_data_in_row

    
    
