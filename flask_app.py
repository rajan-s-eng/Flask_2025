from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# store multiple students
students = []

def add_or_edit_student(index, Fullname, Fathername, Mothername, Address, EmailAddress, MobileNo, DOB, Age, Category, Gender, Course, ModeOfStudy, Subjects):
    student = {
        'Fullname': Fullname,
        'Fathername': Fathername,
        'Mothername': Mothername,
        'Address': Address,
        'EmailAddress': EmailAddress,
        'MobileNo': MobileNo,
        'DOB': DOB,
        'Age': Age,
        'Category': Category,
        'Gender': Gender,
        'Course': Course,
        'ModeOfStudy': ModeOfStudy,
        'Subjects': Subjects
    }

    if index is not None and 0 <= index < len(students):
        students[index] = student
    else:
        students.append(student)

@app.route('/')
def student_list():
    return redirect(url_for('add_or_edit_student_route'))

@app.route('/add_or_edit_student', methods=['GET', 'POST'])
def add_or_edit_student_route():
    if request.method == 'POST':
        index = request.form.get('index', None)
        index = int(index) if index and index.isdigit() else None
        Fullname = request.form['Fullname']
        Fathername = request.form['Fathername']
        Mothername = request.form['Mothername']
        Address = request.form['Address']
        EmailAddress = request.form['EmailAddress']
        MobileNo = (request.form['MobileNo'])
        DOB = request.form['DOB']
        Age = request.form['Age']
        Category = request.form['Category']
        Gender = request.form['Gender']
        Course = request.form['Course']
        ModeOfStudy = request.form['ModeOfStudy']
        Subjects = request.form.getlist('Subjects')
        
        add_or_edit_student(index, Fullname, Fathername, Mothername, Address, EmailAddress, MobileNo, DOB, Age, Category, Gender, Course, ModeOfStudy, Subjects)
        return redirect(url_for('show_entry'))

    index = request.args.get('index', None)
    index = int(index) if index and index.isdigit() else None
    student = students[index] if index is not None and 0 <= index < len(students) else None
    return render_template('add_or_edit_stud.html', student=student, index=index)

@app.route('/show_entry')
def show_entry():
    return render_template('show_entry.html', students=students)

@app.route('/delete_student/<int:index>', methods=['POST'])
def delete_student(index):
    if 0 <= index < len(students):
        del students[index]
    return redirect(url_for('show_entry'))

if __name__=='__main__':
    app.run(debug=True)