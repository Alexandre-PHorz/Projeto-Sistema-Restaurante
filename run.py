from flask import Flask, render_template
from blueprint import admin

app = Flask(__name__)
app.register_blueprint(admin.admin)

@app.route("/")
def home():
    return render_template('index.html')




if __name__ == '__main__':
    app.run(port='8080',debug=True)