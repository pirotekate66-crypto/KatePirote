from flask import Flask, jsonify, request

app = Flask(__name__)

# Sample student data
students = [
    {"id": 1, "name": "Juan", "grade": 85, "section": "Zechariah"},
    {"id": 2, "name": "Maria", "grade": 90, "section": "Zechariah"},
    {"id": 3, "name": "Pedro", "grade": 70, "section": "Zion"}
]

# Homepage
@app.route('/')
def home():
    return """
    <h1>Student Grade API</h1>
    <p>Welcome to my Flask API.</p>
    <p>Use the endpoints below:</p>
    <ul>
        <li>/students → View all students</li>
        <li>/student?name=Juan&grade=85&section=Zechariah</li>
    </ul>
    """

# View all students
@app.route('/students')
def get_students():
    return jsonify(students)

# Check student grade
@app.route('/student')
def get_student():

    name = request.args.get('name', 'Student')
    grade = request.args.get('grade', type=int)
    section = request.args.get('section', 'Zechariah')

    if grade is None:
        return jsonify({
            "error": "Please provide a grade parameter"
        })

    # Determine pass or fail
    if grade >= 75:
        result = "Passed"
    else:
        result = "Failed"

    return jsonify({
        "name": name,
        "grade": grade,
        "section": section,
        "result": result
    })

if __name__ == "__main__":
    app.run(debug=True)
