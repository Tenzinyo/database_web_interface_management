import psycopg2
import os

DATABASE_URL = os.environ.get("DATABASE_URL","postgresql://localhost/sql_database")  
def init_db():
    connection = psycopg2.connect(DATABASE_URL)
    cursor = connection.cursor()

    with open('schema.sql', 'r') as f:
        sql = f.read()

    # Execute each statement separately (psycopg2 doesn't support executescript)
    for statement in sql.split(';'):
        statement = statement.strip()
        if statement:
            cursor.execute(statement)

    connection.commit()
    cursor.close()
    connection.close()

    print('PostgreSQL database successfully initialized with student records')

if __name__ == "__main__":
    init_db()
