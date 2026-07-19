from flask import render_template
from flask import Flask

def register_routes(app: Flask):
    
    @app.route("/")
    def index():
        return render_template("index.html")