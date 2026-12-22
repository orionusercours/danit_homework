#!/usr/bin/python3
import csv
import os
from flask import Flask, jsonify, request

app = Flask(__name__)
CSV_FILE = "students.csv"
FIELDS = ["id", "first_name", "last_name", "age"]


def read_students():
    if not os.path.exists(CSV_FILE):
        return []
    with open(CSV_FILE, mode="r", newline="", encoding="utf-8") as f:
        return [
            {
                "id": int(r["id"]),
                "first_name": r["first_name"],
                "last_name": r["last_name"],
                "age": int(r["age"]),
            }
            for r in csv.DictReader(f)
        ]


def write_students(students):
    with open(CSV_FILE, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(students)


@app.route("/students", methods=["GET"])
def get_students():
    students = read_students()
    last_name = request.args.get("last_name")
    if last_name:
        found = [s for s in students if s["last_name"] == last_name]
        if not found:
            return jsonify({"error": "Not found"}), 404
        return jsonify(found)
    return jsonify(students)


@app.route("/students/<int:student_id>", methods=["GET"])
def get_student(student_id):
    for s in read_students():
        if s["id"] == student_id:
            return jsonify(s)
    return jsonify({"error": "Not found"}), 404


@app.route("/students", methods=["POST"])
def add_student():
    data = request.get_json(silent=True) or {}
    req = {"first_name", "last_name", "age"}
    if not data or set(data) != req:
        return jsonify({"error": "Invalid fields"}), 400

    students = read_students()
    new_id = max((s["id"] for s in students), default=0) + 1
    student = {
        "id": new_id,
        "first_name": data["first_name"],
        "last_name": data["last_name"],
        "age": int(data["age"]),
    }
    students.append(student)
    write_students(students)
    return jsonify(student), 201


@app.route("/students/<int:student_id>", methods=["PUT"])
def put_student(student_id):
    data = request.get_json(silent=True) or {}
    req = {"first_name", "last_name", "age"}
    if not data or set(data) != req:
        return jsonify({"error": "Invalid fields"}), 400

    students = read_students()
    for s in students:
        if s["id"] == student_id:
            s.update({"first_name": data["first_name"], "last_name": data["last_name"], "age": int(data["age"])})
            write_students(students)
            return jsonify(s)
    return jsonify({"error": "Not found"}), 404


@app.route("/students/<int:student_id>", methods=["PATCH"])
def patch_student(student_id):
    data = request.get_json(silent=True) or {}
    if set(data) != {"age"}:
        return jsonify({"error": "Only age is allowed"}), 400

    students = read_students()
    for s in students:
        if s["id"] == student_id:
            s["age"] = int(data["age"])
            write_students(students)
            return jsonify(s)
    return jsonify({"error": "Not found"}), 404


@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    students = read_students()
    new_students = [s for s in students if s["id"] != student_id]
    if len(new_students) == len(students):
        return jsonify({"error": "Not found"}), 404
    write_students(new_students)
    return jsonify({"message": "Deleted"})


if __name__ == "__main__":
    app.run(port=5000, debug=True)