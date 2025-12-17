import yaml
from flask import Flask
from my_project.utils import db

# -----------------------------
# Зчитування конфігурації
# -----------------------------
with open("config/app.yml", "r") as f:
    config = yaml.safe_load(f)

app_config = config['app']
db_config = config['database']

# -----------------------------
# Ініціалізація Flask
# -----------------------------
app = Flask(__name__)
app.config['DEBUG'] = app_config['debug']
app.config['SECRET_KEY'] = app_config['secret_key']
app.config['SQLALCHEMY_DATABASE_URI'] = db_config['uri']
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# -----------------------------
# Ініціалізація SQLAlchemy
# -----------------------------
db.init_app(app)

from my_project.auth.route.player_routes import player_bp

# Реєстрація маршрутів для гравців
app.register_blueprint(player_bp, url_prefix="/api/players")

from my_project.auth.route.goal_routes import goal_bp

from my_project.auth.route.card_routes import card_bp

app.register_blueprint(card_bp, url_prefix="/api/cards")
app.register_blueprint(goal_bp, url_prefix="/api/goals")


from my_project.auth.route.lab_routes import lab_bp
app.register_blueprint(lab_bp)
@app.route("/")
def home():
    return "Flask + MySQL підключення успішне!"



# -----------------------------
if __name__ == "__main__":
    app.run(host=app_config['host'], port=app_config['port'])