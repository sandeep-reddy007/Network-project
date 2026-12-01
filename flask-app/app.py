from flask import Flask
import mysql.connector
import os

app = Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "mysql-db"),
        user=os.getenv("DB_USER", "appuser"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME", "devopsdb")
    )

@app.route('/')
def home():
    return "Flask application connected to Docker Network!"

@app.route('/db')
def database():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT VERSION()")
    result = cursor.fetchone()

    cursor.close()
    conn.close()

    return f"MySQL Version: {result[0]}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)