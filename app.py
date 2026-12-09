import os
import time
import mysql.connector
from flask import Flask, render_template, request, redirect, url_for

app=Flask(__name__)

db_config= {
    'host':os.environ.get('MYSQL_HOST', 'localhost'),
    'user':os.environ.get('MYSQL_USER','root'),
    'password':os.environ.get('MYSQL_PASSWORD','example'),
    'database':os.environ.get('MYSQL_DATABASE','flaskdb')
}
def get_db_connection():
    return mysql.connector.connect(**db_config)

def create_table():
    connection=get_db_connection()
    cursor=connection.cursor()
    cursor.execute(""" create table if not exists messages (
    id INT AUTO_INCREMENT PRIMARY KEY, message varchar(255) NOT NULL)""")
    connection.commit()
    cursor.close()
    connection.close()


@app.route('/')
def home():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM messages")
    messages = cursor.fetchall()

    cursor.close()
    connection.close()
    return render_template('index.html',messages=messages)
@app.route('/about')
def about():
    return "This flask is from about "
@app.route('/submit',methods=['post'])
def submit():
    new_message=request.form.get('message','').strip()
    if  not new_message:
        return "Message cannot be empty"
    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO messages (message) VALUES (%s)",
        (new_message,)
    )

    connection.commit()
    cursor.close()
    connection.close()

    return redirect(url_for('home'))

if __name__ == "__main__":
    create_table()
    app.run(host='0.0.0.0', port=5000, debug=True)