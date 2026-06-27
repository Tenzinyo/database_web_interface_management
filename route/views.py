from flask import Blueprint, render_template

views__bp = Blueprint("views", __name__)
@views__bp.route('/index')
def index():
    return render_template('index.html')
