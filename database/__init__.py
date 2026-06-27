from flask import Flask, jsonify, render_template, request, redirect, url_for
import psycopg2
import psycopg2.extras
import os

app = Flask(__name__)

# Configure the database connection using an environment variable
DATABASE_URL = os.environ.get("DATABASE_URL", "postgresql://localhost/sql_database")

def get_db_connection():
    # Create connection to PostgreSQL database
    connect = psycopg2.connect(DATABASE_URL)
    return connect