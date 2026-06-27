from flask import Flask, Blueprint, jsonify, render_template, request, redirect, url_for
import psycopg2
import psycopg2.extras
from database import get_db_connection
from database.courses_queries import get_course

course_bp = Blueprint("course", __name__)
@course_bp.route('/api/course', methods = ["GET"])
def get_courses_data():
    return jsonify(get_course())

@course_bp.route("/add_course", methods = ["GET", "POST"])
def add_course():
    if request.method == "POST":
        course_name = request.form.get("course_name")
        if course_name:
            connect = get_db_connection()
            try:
                cursor = connect.cursor()
                cursor.execute("INSERT INTO courses (course_name) VALUES (%s)", (course_name,))
                connect.commit()
                cursor.close()
            except Exception as e:
                print(e)
                connect.rollback()
            finally:
                connect.close()
        return redirect(url_for('views.index'))
    return render_template('add_course.html')
    

