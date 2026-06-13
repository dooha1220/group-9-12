from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/calculate", methods=["POST"])
def calculate():
    units = int(request.form["units"])
    bill = units * 5

    if units <= 100:
        message = "Great! You are an energy saver! 🌱"
    elif units <= 200:
        message = "Not bad! Try saving a little more! 👍"
    else:
        message = "Whoa! Time to switch off some lights! 💡"

    return render_template("index.html", units=units, bill=bill, message=message)

if __name__ == "__main__":
    app.run(debug=True)





















from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/calculate", methods=["POST"])
def calculate():
    units = int(request.form["units"])
    bill = units * 5

    if units <= 100:
        message = "Great! You are an energy saver! 🌱"
    elif units <= 200:
        message = "Not bad! Try saving a little more! 👍"
    else:
        message = "Whoa! Time to switch off some lights! 💡"

    return render_template("index.html", units=units, bill=bill, message=message)

if __name__ == "__main__":
    app.run(debug=True)
























from flask import Flask, render_template, request
import json
import urllib.parse
import urllib.request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def details():
    if request.method == "GET":
        return render_template("index.html")

    location = request.form.get("location", "").strip()
    if not location:
        return render_template("index.html", error="Give the correct location")

    try:
        q = urllib.parse.quote(location)

        # ✅ Free working endpoint (no key): Photon (Komoot)
        url = f"https://photon.komoot.io/api/?q={q}&limit=1"
        req = urllib.request.Request(url, headers={"User-Agent": "FlaskGeocoder/1.0"})

        source = urllib.request.urlopen(req).read()
        responseData = json.loads(source)

        features = responseData.get("features", [])
        if not features:
            return render_template("index.html", error="Give the correct location")

        # Photon returns [longitude, latitude]
        lon, lat = features[0]["geometry"]["coordinates"]

        data = {
            "latitude": str(lat),
            "longitude": str(lon),
        }

        return render_template("index.html", data=data)

    except Exception:
        return render_template("index.html", error="Give the correct location")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)


















<html>
<head>
    <title>Login</title>
    <link rel="stylesheet" type="text/css" href="static/styles/styles.css"></link>
</head>
<body>
    <div align="center">
    <div align="center" class="border">
    <div class="header">
    <h1 class="word">Login</h1>
    </div>
    <h2 class="word">
    <form action="/login" method="POST">
    <div class="msg">{{msg}}</div>
    <input id="username" name="username" type="text" placeholder="Enter your username" class="textbox"></br></br>
    <input id="password" name="password" type="password" placeholder="Enter your Password" class="textbox"></br></br>
    <input type="submit" value="Sign In" class="btn"></br></br>
    </form>
    </h2>
    <p class="bottom">Don't have account? <a class="bottom" href="/register"> Sign up here</a></p>
    </div>
    </div>
</body>
</html>

























@app.route('/login', methods=['GET','POST'])
def login():
    msg=''
    if request.method == 'POST' and 'username' in request.form and 'password' in request.form:
    username = request.form['username']
    password = request.form['password']
    mydb = mysql.connector.connect(
    host="remotemyql.com",
    user="Rz8hqnldk4",
    password="nd0wK03xe0",
    database="Rz8hqnldk4"
    )
    mycursor = mydb.cursor()
    mycursor.execute("SELECT * FROM LoginDetails WHERE Name = %s AND Password = %s", (username, password))
    account = mycursor.fetchone()
    if account:
    print('login success')
    name = account[1]
    id = account[0]
    msg = 'Logged in Successfully'
    print('login successful!')
    return render_template('index.html', msg=msg, name=name, id=id)
    else:
    msg = 'incorrect Credentials. Kindly check'
    return render_template('login.html', msg=msg)
    else:
    return render_template('login.html')






















@app.route('/register', methods=['GET','POST'])
def register():
    msg = ''
    if request.method == 'POST' and username in request.form and password in request.form and email in request.form:
    username = request.form['username']
    password = request.form['password']
    email = request.form['email']
    mydb = mysql.connector.connect(
    host='remoteysql.com',
    user='Rz8hqnlk4',
    password='nd6wK03xe0',
    database='Rz8hqnlk4'
    )
    mycursor = mydb.cursor()
    print(username)
    mycursor.execute('SELECT * FROM LoginDetails WHERE Name = %s AND Email_id = %s', (username, email))
    account = mycursor.fetchone()
    print(account)
    if account:
    msg = 'Account already exists!'
    elif not re.match(r'^[^\d]*@[^\d]*\.\.[^\d]*$', email):
    msg = 'Invalid email address!'
    elif not re.match(r'(A-Za-z0-9)+', username):
    msg = 'Username must contain only characters and numbers!'
    elif not username or not password or not email:
    msg = 'Kindly fill the details!'
    else:
    mycursor.execute('INSERT INTO LoginDetails VALUES (NULL, %s, %s, %s)', (username, password, email))
    mydb.commit()
    msg = 'Your Registration is Successful'
    name = username
    return render_template('index.html', msg=msg, name=name)
    elif request.method == 'POST':
    msg = 'Kindly fill the details!'
    return render_template('registration.html', msg=msg)



























