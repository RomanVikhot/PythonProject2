from my_project.auth.domain.player import Player
from my_project.utils import db

class PlayerDAO:
    @staticmethod
    def get_all():
        return Player.query.all()

    @staticmethod
    def get_by_id(player_id):
        return Player.query.get(player_id)

    @staticmethod
    def create(player_data):
        player = Player(**player_data)
        db.session.add(player)
        db.session.commit()
        return player

    @staticmethod
    def update(player_id, player_data):
        player = Player.query.get(player_id)
        if not player:
            return None
        for key, value in player_data.items():
            if hasattr(player, key):
                setattr(player, key, value)
        db.session.commit()
        return player

    @staticmethod
    def delete(player_id):
        player = Player.query.get(player_id)
        if not player:
            return None
        db.session.delete(player)
        db.session.commit()
        return player