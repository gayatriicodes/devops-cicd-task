
import os
from flask import Flask, jsonify
import pymysql

app = Flask(__name__)

def get_db_connection():
    return pymysql.connect(
        host=os.environ["DB_HOST"],
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        database=os.environ["DB_NAME"],
        connect_timeout=5
    )

@app.route("/")
def home():
    return "ACC Task 20 - Database Application Running!"

@app.route("/health")
def health():
    return jsonify(status="healthy")

@app.route("/db-check")
def db_check():
    try:
        connection = get_db_connection()
        with connection.cursor() as cursor:
            cursor.execute("SELECT DATABASE()")
            result = cursor.fetchone()
        connection.close()

        return jsonify(
            status="connected",
            database=result[0]
        )
    except Exception:
        app.logger.exception("Database connection failed")
        return jsonify(status="database connection failed"), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
