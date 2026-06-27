from flask import Flask, Blueprint, jsonify, render_template, request, redirect, url_for
import psycopg2
import psycopg2.extras
from database import get_db_connection
from database.skills_queries import get_skills

skills_bp = Blueprint("skills",__name__)

@skills_bp.route("/api/skills",methods = ["GET"])
def get_skills_data():
    return jsonify(get_skills())

@skills_bp.route("/add_skills", methods = ["GET", "POST"])
def add_skills():
    if request.method =="POST":
        technical_skill = request.form.get("technical_skill")
        interpersonal_skill = request.form.get("interpersonal_skill")
        if technical_skill and interpersonal_skill:
            connect = get_db_connection()
            try:
                cursor = connect.cursor()
                cursor.execute("INSERT INTO skills (technical_skill, interpersonal_skill) VALUES (%s, %s)", (technical_skill, interpersonal_skill))
                connect.commit()
                cursor.close()
            except Exception as e:
                print(e)
                connect.rollback()
            finally:
                connect.close()
        return redirect(url_for('views.index'))
    return render_template('add_skills.html')