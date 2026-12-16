from flask import Flask, request, jsonify
from student import Student

app = Flask(__name__)

# Initial sample data
students = {
    "20230875": Student("20230875", "Sudenur", "Information Systems and Technologies", 3.4)
}

# GET all students
@app.route("/students", methods=["GET"])
def get_students():
    student_list = []
    for s in students.values():
        student_list.append({
            "student_id": s.student_id,
            "name": s.name,
            "dept": s.dept,
            "gpa": s.gpa,
            "courses": s.courses
        })
    return jsonify(student_list), 200

# GET a single student by ID
@app.route("/students/<student_id>", methods=["GET"])
def get_student(student_id):
    if student_id not in students:
        return jsonify({"message": "Student not found"}), 404
    
    s = students[student_id]
    return jsonify({
        "student_id": s.student_id,
        "name": s.name,
        "dept": s.dept,
        "gpa": s.gpa,
        "courses": s.courses
    }), 200

# POST a new student
@app.route("/students", methods=["POST"])
def add_student():
    data = request.get_json()
    student_id = data.get("student_id")
    
    if student_id in students:
        return jsonify({"message": "Student already exists"}), 400
    
    new_student = Student(
        student_id,
        data.get("name"),
        data.get("dept"),
        data.get("gpa", 0.0)
    )
    students[student_id] = new_student
    return jsonify({"message": "Student added successfully"}), 201

# PUT to update student GPA
@app.route("/students/<student_id>/gpa", methods=["PUT"])
def update_gpa(student_id):
    if student_id not in students:
        return jsonify({"message": "Student not found"}), 404
    
    data = request.get_json()
    students[student_id].update_gpa(data.get("gpa"))
    return jsonify({"message": "GPA updated", "gpa": students[student_id].gpa}), 200

# POST to add a course to a student
@app.route("/students/<student_id>/courses", methods=["POST"])
def add_course(student_id):
    if student_id not in students:
        return jsonify({"message": "Student not found"}), 404
    
    data = request.get_json()
    students[student_id].add_course(data.get("course_name"))
    return jsonify({"message": "Course added", "courses": students[student_id].courses}), 200

# DELETE a student
@app.route("/students/<student_id>", methods=["DELETE"])
def delete_student(student_id):
    if student_id not in students:
        return jsonify({"message": "Student not found"}), 404
    
    del students[student_id]
    return jsonify({"message": "Student deleted"}), 200

if __name__ == "__main__":
    app.run(debug=True)
