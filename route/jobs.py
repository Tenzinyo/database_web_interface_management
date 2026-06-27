from flask import Flask, Blueprint, jsonify, render_template, request, redirect, url_for
import psycopg2
import psycopg2.extras
from database import get_db_connection
from database.jobs_queries import get_jobs, match_jobs_to_student_with_courses, match_jobs_to_student_with_skills, add_job_course_requirement, add_job_skills_requirement

jobs_bp = Blueprint("jobs", __name__)
@jobs_bp.route('/api/jobs', methods = ["GET"])
def get_jobs_data():
    return jsonify(get_jobs())

@jobs_bp.route("/add_job", methods = ["GET", "POST"])
def add_job():  
    if request.method == "POST":
        job_title = request.form.get("job_title")
        company_name = request.form.get("company_name")
        if job_title and company_name:
            connect = get_db_connection()
            try:
                cursor = connect.cursor()
                cursor.execute("INSERT INTO jobs (job_title, company_name) VALUES (%s, %s)", (job_title, company_name))
                connect.commit()
                cursor.close()
            except Exception as e:
                print(e)
                connect.rollback()
            finally:
                connect.close()
        return redirect(url_for('views.index'))
    return render_template('add_job.html')

@jobs_bp.route("/match_jobs_skills/<int:student_id>", methods = ["GET"])
def match_job_with_skills(student_id):
    matched_jobs = match_jobs_to_student_with_skills(student_id)
    return jsonify(matched_jobs)

@jobs_bp.route("/match_jobs_courses/<int:student_id>", methods = ["GET"])
def match_jobs_courses(student_id):
    matched_job = match_jobs_to_student_with_courses(student_id)
    return jsonify(matched_job)

@jobs_bp.route('/job/<int:job_id>/add_course_requirement', methods=["POST"])
def link_job_course(job_id):
    course_id = request.form.get("course_id")
    if course_id:
        add_job_course_requirement(job_id, course_id)
    return redirect(url_for('views.index'))

@jobs_bp.route('/job/<int:job_id>/add_skill_requirement', methods=["POST"])
def link_job_skill(job_id):
    skillset_id = request.form.get("skillset_id")
    if skillset_id:
        add_job_skills_requirement(job_id, skillset_id)
    return redirect(url_for('views.index'))


