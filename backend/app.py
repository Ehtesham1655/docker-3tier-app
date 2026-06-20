from flask import Flask, jsonify
from flask_cors import CORS
import mysql.connector

app = Flask(__name__)
CORS(app)

@app.route('/employees')
def employees():

    conn = mysql.connector.connect(
        host="mysql",
        user="root",
        password="root123",
        database="companydb"
    )

    cursor = conn.cursor()
    cursor.execute("SELECT * FROM employees")

    data = cursor.fetchall()

    result = []

    for row in data:
        result.append({
            "id": row[0],
            "name": row[1]
        })

    conn.close()

    return jsonify(result)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
