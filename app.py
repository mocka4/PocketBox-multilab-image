from flask import Flask
from config import Config
from extensions import db, login_manager

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    login_manager.init_app(app)

    from routes.auth import auth
    from routes.main import main
    from routes.labs import labs
    from routes.flags import flags

    app.register_blueprint(auth)
    app.register_blueprint(main)
    app.register_blueprint(labs)
    app.register_blueprint(flags)

    with app.app_context():
        db.create_all()

    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)