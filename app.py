from flask import Flask, jsonify, render_template, request, redirect, url_for
import psycopg2
import psycopg2.extras
import os
from route.students import student_bp
from route.views import views__bp
from route.courses import course_bp
from route.jobs import jobs_bp
from route.skills import skills_bp

app = Flask(__name__)

# Configure the database connection using an environment variable
app.register_blueprint(student_bp)
app.register_blueprint(views__bp)
app.register_blueprint(course_bp)
app.register_blueprint(jobs_bp)
app.register_blueprint(skills_bp)
if __name__ == "__main__":
    app.run(debug=True)
