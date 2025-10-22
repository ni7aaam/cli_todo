from flask import Flask, render_template, request, redirect
import sqlite3
from datetime import datetime

app = Flask(__name__)

# ---------- DATABASE SETUP ----------
def get_db_connection():
    conn = sqlite3.connect('tasks.db')
    conn.row_factory = sqlite3.Row
    return conn


# ---------- ROUTES ----------
@app.route('/')
def index():
    conn = get_db_connection()
    tasks = conn.execute('SELECT id, task, deadline, status FROM tasks').fetchall()
    conn.close()
    return render_template('index.html', tasks=tasks)


@app.route('/add', methods=['POST'])
def add():
    task = request.form['task']
    deadline = request.form['deadline']

    if task.strip() != '':
        conn = get_db_connection()
        conn.execute(
            'INSERT INTO tasks (task, deadline, status) VALUES (?, ?, ?)',
            (task, deadline, 'pending')
        )
        conn.commit()
        conn.close()
    return redirect('/')


@app.route('/done/<int:task_id>')
def done(task_id):
    conn = get_db_connection()
    conn.execute("UPDATE tasks SET status='done' WHERE id=?", (task_id,))
    conn.commit()
    conn.close()
    return redirect('/')


@app.route('/pending/<int:task_id>')
def pending(task_id):
    conn = get_db_connection()
    conn.execute("UPDATE tasks SET status='pending' WHERE id=?", (task_id,))
    conn.commit()
    conn.close()
    return redirect('/')


@app.route('/edit/<int:task_id>', methods=['GET', 'POST'])
def edit(task_id):
    conn = get_db_connection()
    if request.method == 'POST':
        task = request.form['task']
        deadline = request.form['deadline']
        status = request.form['status']
        conn.execute(
            'UPDATE tasks SET task=?, deadline=?, status=? WHERE id=?',
            (task, deadline, status, task_id)
        )
        conn.commit()
        conn.close()
        return redirect('/')
    else:
        task = conn.execute('SELECT * FROM tasks WHERE id=?', (task_id,)).fetchone()
        conn.close()
        return render_template('edit.html', task=task)


@app.route('/delete/<int:task_id>')
def delete(task_id):
    conn = get_db_connection()
    conn.execute('DELETE FROM tasks WHERE id=?', (task_id,))
    conn.commit()
    conn.close()
    return redirect('/')


if __name__ == '__main__':
    app.run(debug=True)
