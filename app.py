from flask import Flask, render_template, request, redirect, url_for
from database import get_db_connection, init_db

app  = Flask(__name__)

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
        title = request.form['title']
        amount = request.form['amount']
        category = request.form['category']
        date = request.form['date']
        notes = request.form['notes']

        if not title or not amount or not category or not date:
            return  render_template('add_expense.html', error='Please fill in all required fields.')
        
        conn = get_db_connection()
        conn.execute('''
                 INSERT INTO expenses (title, amount,category,date,notes)
                     VALUES (?, ?, ?, ?, ?)
        ''', (title, amount, category, date, notes))
        conn.commit()
        conn.close()  

        return redirect(url_for('index'))

    return render_template('add_expense.html')      

if __name__ == '__main__':
    app.run(debug=True)