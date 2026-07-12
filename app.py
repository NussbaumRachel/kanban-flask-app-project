from flask import Flask, render_template, request, jsonify
import json
import os

app = Flask(__name__)

DB_PATH = "database/db.json"


def read_db():
    if not os.path.exists(DB_PATH):
        return []

    with open(DB_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def write_db(data):
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

    with open(DB_PATH, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


@app.route("/")
def home():
    tasks = read_db()
    return render_template("index.html", tasks=tasks)


@app.route("/tasks", methods=["GET"])
def get_tasks():
    return jsonify(read_db())


@app.route("/tasks", methods=["POST"])
def create_task():

    data = request.json

    tasks = read_db()

    new_task = {
        "id": len(tasks) + 1,
        "title": data["title"],
        "completed": False
    }

    tasks.append(new_task)

    write_db(tasks)

    return jsonify(new_task), 201


@app.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):

    data = request.json

    tasks = read_db()

    for task in tasks:

        if task["id"] == task_id:

            if "title" in data:
                task["title"] = data["title"]

            if "completed" in data:
                task["completed"] = data["completed"]

            write_db(tasks)

            return jsonify(task)

    return jsonify({"error": "Task not found"}), 404


@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):

    tasks = read_db()

    tasks = [task for task in tasks if task["id"] != task_id]

    write_db(tasks)

    return jsonify({"message": "Task deleted"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)