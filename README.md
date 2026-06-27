## How It Works

1. **Database (`database.py`):**
   - `get_db_connection()` opens a connection to the SQLite database
   - `conn.row_factory = sqlite3.Row` converts rows to dictionaries for easier access
   - `init_db()` creates the expenses table if it doesn't exist

2. **Routes (`app.py`):**
   - `/` displays all expenses sorted by newest first
   - `/add_expense` shows the form (GET) and saves expenses (POST)

3. **Templates:**
   - `base.html` provides the header, navigation, and overall structure
   - `index.html` extends base.html and displays the expense table
   - `add_expense.html` extends base.html and shows the form

## Database Schema

```sql
CREATE TABLE expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    amount REAL NOT NULL,
    category TEXT NOT NULL,
    date TEXT NOT NULL,
    notes TEXT
)
```

## Security Features

- **Parameterized Queries:** Uses `?` placeholders to prevent SQL injection
- **Frontend Validation:** HTML `required` attributes on form fields
- **Backend Validation:** Server-side checks for required fields

## Known Vulnerabilities & Improvements

### Vulnerabilities
1. **No User Authentication:** Anyone can view and modify any expense. Multi-user isolation needed.
2. **XSS Risk in Notes Field:** If someone enters HTML/JavaScript, it could execute when displayed. Need to escape HTML output.
3. **No Data Persistence Across Sessions:** No user login means all expenses are global, not personal.

### Future Improvements
1. Add **edit** and **delete** buttons for expenses
2. Add **expense totals** and category breakdowns
3. Add **user authentication** so each user sees only their own expenses
4. Add **filtering by category** and **date range search**
5. Export expenses to **CSV/PDF**
6. Add **budget limits** and alerts
7. Add **charts** showing spending trends

## What I Learned

1. **Jinja2 Template Syntax:** Using `{% if %}...{% endif %}` and `{% for %}...{% endfor %}` for conditional rendering and loops
2. **SQLite Data Loading:** How `conn.row_factory = sqlite3.Row` makes database results act like dictionaries
3. **Error Tracking:** Flask's debug mode in VS Code terminal shows detailed error messages with line numbers
4. **Request Handling:** `request.form` captures data from HTML form submissions
5. **Flask Routing:** How `@app.route()` decorators map URLs to Python functions
6. **Parameterized Queries:** Why using `?` placeholders prevents SQL injection attacks

## Code Explanation

### database.py - get_db_connection()
```python
def get_db_connection():
    conn = sqlite3.connect('expenses.db')
    conn.row_factory = sqlite3.Row
    return conn
```
Opens a connection to the database and sets `row_factory` so results can be accessed like dictionaries (`expense['title']` instead of `expense[0]`).

### app.py - add_expense route
```python
@app.route('/add_expense', methods=['GET', 'POST'])
def add_expense():
    if request.method == 'POST':
        # Read form data
        title = request.form['title']
        amount = request.form['amount']
        # ... validate and insert into database
```
The `methods=['GET', 'POST']` decorator tells Flask to accept both:
- GET: Show the empty form
- POST: Process the submitted form data

The `?` placeholders in the SQL query prevent SQL injection:
```python
conn.execute('''
    INSERT INTO expenses (title, amount, category, date, notes)
    VALUES (?, ?, ?, ?, ?)
''', (title, amount, category, date, notes))
```

## Author
Kwadjo Afriyie Okrah

## Date Started
June 27, 2026