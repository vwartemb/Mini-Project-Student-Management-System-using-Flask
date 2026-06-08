from flask import Flask, request, jsonify

app = Flask(__name__)

students = [
    {"id": 1, "name": "Alice", "course": "Computer Science"},
    {"id": 2, "name": "Bob", "course": "Data Science"}
]
# Display all of the students
@app.get("/students")
def get_students():
    return jsonify(students)

# get student by id
@app.get("/students/<int:id>")
def get_students_by_id(id):
    # next is used to get the first matching item from the iterator
    student = next((s for s in students if s["id"] == id), None)
    if student is None:
        return jsonify({"error": "Student not found"}), 404
    return jsonify(student)

# Add a new student 
@app.post("/students")
def add_student():
    data = request.get_json()
    name = data["name"]
    course = data["course"]
    
    # generate a new unique id 
    new_id = max(s["id"] for s in students) + 1
    
    # build the student dictionary and append it to the json file
    new_student = {"id": new_id, "name": name, "course": course}
    students.append(new_student)
    return jsonify(new_student), 201 # return only the new student

# Update student info
@app.put("/students/<int:id>")
def update_student_info(id):
    data = request.get_json()
    student = next((s for s in students if s["id"] == id), None)
    
    if student is None:
        return jsonify({"error": "Student not found"}), 404
    
    student["name"] = data["name"]
    student["course"] = data["course"]
    
    return jsonify(student)

# Delete a student
@app.delete("/students/<int:id>")
def delete_student(id):
    student = next((s for s in students if s["id"] == id), None)
    
    if student is None:
        return jsonify({"error": "Student not found"}), 404
    
    students.remove(student)
    return jsonify({"message": "Student deleted successfully"}), 200
                


if __name__ == "__main__":
    app.run(debug=True)