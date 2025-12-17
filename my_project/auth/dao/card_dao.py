from my_project.auth.domain.card import Card
from my_project.utils import db

class CardDAO:
    @staticmethod
    def get_all():
        return Card.query.all()

    @staticmethod
    def get_by_id(card_id):
        return Card.query.get(card_id)

        # === НОВИЙ МЕТОД ===
    @staticmethod
    def get_by_player_id(player_id):
         return Card.query.filter_by(player_id=player_id).all()
        # ===================

    @staticmethod
    def create(card_data):
        card = Card(**card_data)
        db.session.add(card)
        db.session.commit()
        return card

    @staticmethod
    def update(card_id, card_data):
        card = Card.query.get(card_id)
        if not card:
            return None
        for key, value in card_data.items():
            if hasattr(card, key):
                setattr(card, key, value)
        db.session.commit()
        return card

    @staticmethod
    def delete(card_id):
        card = Card.query.get(card_id)
        if not card:
            return None
        db.session.delete(card)
        db.session.commit()
        return card

