from flask import Flask

from config import Config
from database import db
from routes import register_blueprints


def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)
    
    # print(app.config["SQLALCHEMY_DATABASE_URI"])
    # print(app.config["SECRET_KEY"])

    db.init_app(app)

    register_blueprints(app)

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)