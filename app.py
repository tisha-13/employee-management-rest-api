from flask import Flask, request, jsonify
from flask_cors import CORS
import mysql.connector

app = Flask(__name__)
CORS(app)

# MySQL Connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="admin",  # add your mysql password if any
    database="companydb"
)

cursor = db.cursor()

# API Route
@app.route('/add_employee', methods=['POST'])
def add_employee():

    data = request.json

    fullname = data['fullname']
    department = data['department']
    salary = data['salary']

    query = """
    INSERT INTO employees (fullname, department, salary)
    VALUES (%s, %s, %s)
    """

    values = (fullname, department, salary)

    cursor.execute(query, values)

    db.commit()

    cursor.execute("SELECT * FROM employees")

    rows = cursor.fetchall()

    return jsonify({
        "message": "Employee added successfully",
        "data": rows
    })

if __name__ == '__main__':
    app.run(debug=True)