import psycopg2.extras                             
from database import get_db_connection

def get_skills():
    connect = None
    try:
        connect = get_db_connection()
        cursor = connect.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
        query = "SELECT technical_skill, interpersonal_skill FROM skills"
        cursor.execute(query)
        skills_data = cursor.fetchall()
    except Exception as e:
        print(e)
        skills_data = []
    
    finally:
        if connect:
            connect.close()
    return skills_data

