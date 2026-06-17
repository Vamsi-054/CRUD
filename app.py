from flask import Flask, render_template, request,redirect,url_for
import sqlite3

app = Flask(__name__)

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/home')
def index():
    return render_template('index.html')

connect = sqlite3.connect('data.db')
create_table_query = """
CREATE TABLE IF NOT EXISTS PARTICIPANTS (
    id INTEGER PRIMARY KEY,
    name TEXT,
    email TEXT,
    city TEXT,
    country TEXT,
    phno TEXT
);
"""
connect.execute(create_table_query)

@app.route('/join', methods=['GET','POST'])
def join():
    if request.method == 'POST':
        # id=request.form['id']
        name = request.form['name']
        email = request.form['email']
        city = request.form['city']
        country = request.form['country']
        phno = request.form['phno']
        with sqlite3.connect("data.db") as con:
            cursor = con.cursor()
            cursor.execute("INSERT INTO PARTICIPANTS \
            (name,email,city,country,phno) VALUES (?,?,?,?,?)",
                           (name, email, city, country, phno))
            con.commit()
        return render_template("index.html")
    else:
        return render_template('join.html')

@app.route('/participants')
def participants():
    connect = sqlite3.connect('data.db')
    cursor = connect.cursor()
    cursor.execute('SELECT * FROM PARTICIPANTS')
    data = cursor.fetchall()
    return render_template("participants.html", data=data)


@app.route('/update/<user_id>',methods=['GET'])
def update(user_id):
    connect = sqlite3.connect('data.db')
    cursor = connect.cursor()
    cursor.execute(f"SELECT * FROM participants WHERE id = '{user_id}';")
    data = cursor.fetchone()
    return render_template("update.html", data=data)


@app.route('/delete/<user_id>',methods=['GET'])
def delete(user_id):
    connect = sqlite3.connect('data.db')
    cursor = connect.cursor()
    cursor.execute(f"DELETE FROM participants WHERE id = '{user_id}';")
    connect.commit()
    connect.close()
    return redirect(url_for("participants"))

@app.route('/update_user/<user_id>', methods=['POST'])
def update_user(user_id):
    if request.method == 'POST':
        # id=request.form['id']
        name = request.form['name']
        email = request.form['email']
        city = request.form['city']
        country = request.form['country']
        phno = request.form['phno']
        with sqlite3.connect("data.db") as con:
            cursor = con.cursor()
            cursor.execute(f"Update PARTICIPANTS set name='{name}' ,email='{email}',city='{city}',country='{country}',phno='{phno}' where id='{user_id}'")
            # connect.commit()
        return render_template("index.html")
    else:
        return render_template('join.html')

if __name__ == '__main__':
    app.run(debug=True)