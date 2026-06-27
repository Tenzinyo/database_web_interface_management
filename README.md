--Features-- 
Primary Database: PostgreSQL (Production-grade relational database).

Data Integrity: Implements strict schemas with SERIAL primary keys and FOREIGN KEY constraints to link students to their courses.

Concurrency: Unlike SQLite, this system supports multiple simultaneous write operations, making it suitable for high-traffic environments like a university check-in desk.

Environment-Based Config: DATABASE_URL environment variable to decouple the application code from the database credentials, following industry security standards.

--Tech Stack--
Backend: Python 3, Flask
Database: SQLite3
Frontend: HTML5, CSS3 (Vanilla JS for data fetching)
Testing: Pytest

--How to run-- 
Bash commands:
    - createdb handshake
    - pip install -r requirements.txt
    - python setup_db.py
    - python app.py

Install:
    - pip install psycopg2-binary
    - pip install flask psycopg2-binary

Brew commands:
    - brew services start postgresql@16

Testing bash command:
    - pytest test_app.py

Example prompts

Prompts:

- I’m building an HTML form to add students to my SQLite database. Can you show me how to use parameterized queries in Python so I can prevent SQL injection
- My Flask app is running, could you help me refactor my database connection code? I want to make sure I'm using a context manager so my connections always close properly, even if there's an error.
- What happens if my database is locked or the disk is full? Will a try-except block added to my Python code prevent a crash, but instead shows a friendly error message to the user?
- Ways to refactor my code to reduce trade offs and enhance performance

Initial Setup: 

handshake_project/
│── app.py
│── schema.sql
│── setup_db.py
├── database/
├── test_app.py
├── student_queries.py
│
├── static/
│   ├── index.js
│   ├── style.css
│
├──templates/
│   ├── index.html
│   ├── add_user.html

Trade offs:
As we scale it would be imapct:
-readability
-debugging
-collaboration
-testing
-adding new features

Refactored Setup

handshake_project/                      
├── app.py                                        
├── schema.sql                                    
├── setup_db.py                                   
├── database.db                                   
├── requirements.txt                     
├── test_app.py                                   
├── README.md                                     
│                                                 
├── database/                                     
│   ├── __init__.py                           
│   └── student_queries.py  , course, skill,job  
│
├── routes/                                       
│   ├── __init__.py
│   └── students.py 
│   └── views.py 
│                                                 
├── static/                                       
│   ├── index.js                                  
│   └── style.css                                 
│                                                 
└── templates/                                    
    ├── index.html                                
    └── add_user.html
