from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime

app = Flask(__name__)

employees = []

def compute_age(birth_date):
    today = datetime.today()
    return today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))

def add_or_edit_employee(index, name, department, position, birth_date, hra, da, basic_salary):
    age = compute_age(datetime.strptime(birth_date, '%Y-%m-%d'))
    total_salary = hra + da + basic_salary
    employee = {
        'name': name,
        'department': department,
        'position': position,
        'birth_date': birth_date,
        'age': age,
        'hra': hra, 
        'da': da,
        'basic_salary': basic_salary,
        'total_salary': total_salary
    }

    if index is not None and 0 <= index < len(employees):
        employees[index] = employee
    else: 
        employees.append(employee)
        
@app.route('/')
def emp_list():
    return render_template('add_or_edit_emp.html')

@app.route('/add_or_edit_employee', methods=['GET', 'POST'])
def add_or_edit_employee_route():
    if request.method == 'POST':
        index = request.form.get('index', None)
        index = int(index) if index and index.isdigit() else None
        name = request.form['name']
        department = request.form['department']
        position = request.form['position']
        birth_date = request.form['birth_date']
        hra = float(request.form['hra'])
        da = float(request.form['da'])
        basic_salary = float(request.form['basic_salary'])

        add_or_edit_employee(index, name, department, position, birth_date, hra, da, basic_salary)
        return redirect(url_for('show_emp'))
    
    index = request.args.get('index', None)
    index = int(index) if index and index.isdigit() else None
    employee = employees[index] if index is not None and 0 <= index < len(employees) else None
    return render_template('add_or_edit_emp.html', employee=employee, index=index)

@app.route('/show_emp')
def show_emp():
    return render_template('show_emp.html', employees=employees)

@app.route('/delete_employee/<int:index>', methods=['POST'])
def delete_employee(index):
    if 0 <= index < len(employees):
        del employees[index]
    return redirect(url_for('show_emp'))

if __name__=='__main__':
    app.run(debug=True)