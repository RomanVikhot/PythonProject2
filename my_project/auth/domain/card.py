from my_project.utils import db

class Card(db.Model):
    __tablename__ = 'cards'

    card_id = db.Column(db.Integer, primary_key=True)
    match_id = db.Column(db.Integer, nullable=False)
    player_id = db.Column(db.Integer, nullable=False)
    team_id = db.Column(db.Integer, nullable=False)
    card_type = db.Column(db.String(20), nullable=False) # 'Yellow' або 'Red'
    minute_of_card = db.Column(db.Integer, nullable=False)

    def to_dict(self):
        return {
            "card_id": self.card_id,
            "match_id": self.match_id,
            "player_id": self.player_id,
            "team_id": self.team_id,
            "card_type": self.card_type,
            "minute_of_card": self.minute_of_card
        }



