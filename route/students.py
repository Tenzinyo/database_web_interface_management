from flask import Flask, Blueprint, jsonify, render_template, request, redirect, url_for
import psycopg2
import psycopg2.extras
from database import get_db_connection
from database.student_queries import get_student, add_student_course, add_student_skill

student_bp = Blueprint("student", __name__)

@student_bp.route('/api/student', methods= ['GET'])
def get_student_data():
    """ Endpoint to fetch student data"""
    return jsonify(get_student())

@student_bp.route('/new_user', methods = ["GET", "POST"])
def new_user():
    if request.method == "POST":
        student_id = request.form.get("student_id")
        first_name = request.form.get("first_name")
        last_name = request.form.get("last_name")
        if first_name and last_name:
            connect = get_db_connection()
            try:
                
                cursor = connect.cursor()
                cursor.execute("INSERT INTO student (student_id,first_name, last_name) VALUES (%s,%s, %s)", (student_id,first_name, last_name))
                connect.commit()
                cursor.close()
            except Exception as e:
                print(e)
                connect.rollback()
            finally:
                connect.close()
        return redirect(url_for('views.index'))
    return render_template('add_user.html')

@student_bp.route('/student/<int:student_id>/add_course', methods=["POST"])
def link_student_course(student_id):
    course_id = request.form.get("course_id")
    if course_id:
        add_student_course(student_id, course_id)
    return redirect(url_for('views.index'))

@student_bp.route('/student/<int:student_id>/add_skill', methods=["POST"])
def link_student_skill(student_id):
    skillset_id = request.form.get("skillset_id")
    if skillset_id:
        add_student_skill(student_id, skillset_id)
    return redirect(url_for('views.index'))