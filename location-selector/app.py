
from flask import Flask, render_template, jsonify, request
import mysql.connector
from dotenv import load_dotenv
from pathlib import Path
import os

app = Flask(__name__)

# Load the .env file from LankaGeo root
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


def get_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "lankageo")
    )


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/locations")
def get_locations():
    level = request.args.get("level", type=int)
    parent_id = request.args.get("parent_id")

    if level not in [1, 2, 3, 4]:
        return jsonify({"error": "Invalid level"}), 400

    if level == 1:
        if parent_id:
            return jsonify({"error": "Province should not have a parent"}), 400
    elif not parent_id:
        return jsonify({"error": "Parent ID is required"}), 400

    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        if level == 1:
            query = """
                SELECT id, name_en, name_local
                FROM locations
                WHERE level = 1
                ORDER BY name_en
            """
            cursor.execute(query)

        else:
            query = """
                SELECT id, name_en, name_local
                FROM locations
                WHERE level = %s AND parent_id = %s
                ORDER BY name_en
            """
            cursor.execute(query, (level, parent_id))

        locations = cursor.fetchall()

        return jsonify(locations)

    except mysql.connector.Error as error:
        return jsonify({"error": str(error)}), 500

    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()


if __name__ == "__main__":
    app.run(debug=True)
