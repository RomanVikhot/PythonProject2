from my_project.utils import db

class Player(db.Model):
    __tablename__ = 'players'

    # Використовуємо player_id як первинний ключ, як на скриншоті
    player_id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50), nullable=False)
    position = db.Column(db.String(30), nullable=True)
    shirt_number = db.Column(db.Integer, nullable=True)
    date_of_birth = db.Column(db.Date, nullable=True)
    nationality = db.Column(db.String(50), nullable=True)
    team_id = db.Column(db.Integer, nullable=False) # Припускаємо, що це зовнішній ключ або просто ID команди

    def to_dict(self):
        return {
            "player_id": self.player_id,
            "first_name": self.first_name,
            "last_name": self.last_name,
            "position": self.position,
            "shirt_number": self.shirt_number,
            # Конвертуємо дату в рядок для JSON, якщо вона існує
            "date_of_birth": str(self.date_of_birth) if self.date_of_birth else None,
            "nationality": self.nationality,
            "team_id": self.team_id
        }