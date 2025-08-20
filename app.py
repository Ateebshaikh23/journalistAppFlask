from flask import Flask, render_template, jsonify
import requests

app = Flask(__name__)


@app.route("/")
def homePage():
    return render_template("home.html")


@app.route("/user")
def getuser():
    url = "https://jsonplaceholder.typicode.com/users"
    response = requests.get(url)

    if response.status_code == 200:
        users = response.json()
        return render_template("users.html", users=users)
    else:
        return " something is invalid"
