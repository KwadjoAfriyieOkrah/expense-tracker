from flask import Flask, render_template, request, redirect,url_for,session
from database import get_db_connection, init_db

app  = Flask(__name__)
app.secret_key = 'your-secret-key-change-this'

init_db()

@app.route('/')
def index():
    conn = get_db_connection()
    expenses = conn.execute('SELECT * FROM expenses ORDER BY date DESC').fetchall()
    conn.close()
    return render_template('index.html', expenses=expenses)


@app.route('/add_expense', methods=['GET', 'POST'])
def add_expense():
    if request.method == 'POST':
        title = request.form['title'].strip()
        category = request.form['category']
        date = request.form['date']
        notes = request.form['notes'].strip()

        #validate title
        if not title:
            return render_template('add_expense.html', error='Title is required.')
        if len(title) >100:
            return render_template('add_expense.html', error='Title must be 100 characters or less.')
        
        #Validate Amount
        try:
            amount =float(request.form['amount']) 
        except ValueError:
            return render_template('add_expense.html', error='Amount must be greater than.')
        if amount <=0:
            return render_template('add_expense.html', error='Amount must be greater than 0')
        #Validate category.
        if not category:
            return render_template('add_expense.html', error='Category is required.')
        #Validate date
        if not date:
            return render_template('add_expense.html', error='Date required')
        
        #all validation passed - insert into database
        conn = get_db_connection()
        conn.execute('''
            INSERT INTO expenses (title, amount,category,date,notes)
            VALUES (?, ?, ?, ?, ?)
        ''', (title, amount, category, date, notes))
        conn.commit()
        conn.close()  

        session['success_message'] = f"✅ Expense '{title}'  saved successfully!" 
        return redirect(url_for('index'))
        
    return render_template('add_expense.html')      

if __name__ == '__main__':
    app.run(debug=True) 