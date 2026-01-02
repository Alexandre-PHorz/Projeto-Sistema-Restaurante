from flask import Flask, render_template
from blueprint.admin import admin
from blueprint.api import api
from blueprint.cardapio import cardapio

app = Flask(__name__)
app.register_blueprint(admin)
api.register_blueprint(cardapio)
app.register_blueprint(api)


@app.route("/")
@app.route('/home')
def home():
    return render_template('index.html')

@app.route("/login")
def login_page():
    return render_template("log.html")


if __name__ == '__main__':
    app.run(port='8080',debug=True)