import psycopg2.extras                             
from database import get_db_connection     

def get_jobs():
    connect = None
    try:
        connect = get_db_connection()
        cursor = connect.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
        query = "SELECT job_title, company_name FROM jobs"
        cursor.execute(query)
        jobs_data = cursor.fetchall()
    except Exception as e:
        print(e)
        jobs_data = []
    
    finally:
        if connect:
            connect.close()
    return jobs_data

def insert_job(job_title, company_name):
    connect = None
    try:
        connect = get_db_connection()
        cursor = connect.cursor()
        cursor.execute("INSERT INTO jobs (job_title, company_name) VALUES (%s, %s)", (job_title, company_name))
        connect.commit()
        cursor.close()
    except Exception as e:
        print(e)
        connect.rollback()
    finally:
        if connect:
            connect.close()
            
def add_job_course_requirement(job_id, course_id):
    connect = None
    try:
        connect = get_db_connection()
        cursor = connect.cursor()
        cursor.execute("INSERT INTO job_requirements_courses (job_id, course_id) VALUES (%s,%s)", (job_id, course_id))
        connect.commit()
        cursor.close()
    except Exception as e:
        print(e)
        connect.rollback()
    finally:
        if connect:
            connect.close()

def add_job_skills_requirement(job_id, skillset_id):
    connect = None
    try:
        connect = get_db_connection()
        cursor = connect.cursor()
        cursor.execute("INSERT INTO job_requirements_skills (job_id, skillset_id) VALUES (%s,%s)", (job_id, skillset_id))
        connect.commit()
        cursor.close()
    except Exception as e:
        print(e)
        connect.rollback()
    finally:
        if connect:
            connect.close()
            
def match_jobs_to_student_with_skills(student_id):
    connect = None
    try:
        connect = get_db_connection()
        cursor = connect.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
        query = """
            SELECT DISTINCT
            j.job_title, 
            j.company_name 
            
            FROM jobs j
            JOIN job_requirements_skills jrs ON j.job_id = jrs.job_id
            WHERE  jrs.skillset_id IN (
                SELECT skillset_id
                FROM student_skills
                WHERE student_id = %s
                )
        """
        cursor.execute(query, (student_id,))
        matched_jobs = cursor.fetchall()
    except Exception as e:
        print(e)
        matched_jobs = []
    finally:
        if connect:
            connect.close()
    return matched_jobs

def match_jobs_to_student_with_courses(student_id):
    connect = None
    try:
        connect = get_db_connection()
        cursor = connect.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
        query = """
            SELECT DISTINCT 
             j.job_title, j.company_name
             FROM jobs j
             JOIN job_requirements_courses jrc ON j.job_id = jrc.job_id
             WHERE jrc.course_id IN(
                 SELECT course_id FROM student_courses WHERE student_id = %s 
             )
                
        """
        cursor.execute(query, ( student_id,))
        matched_jobs = cursor.fetchall()
    except Exception as e:
        print(e)
        matched_jobs = []
    finally:
        if connect:
            connect.close()
    return matched_jobs
        
        
    
    