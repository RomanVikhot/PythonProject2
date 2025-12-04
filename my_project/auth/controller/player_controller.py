from my_project.auth.dao.player_dao import PlayerDAO


class PlayerController:
    @staticmethod
    def create_player(data):
        # Перевірка обов'язкових полів
        required_fields = ['first_name', 'last_name', 'team_id']
        if not all(field in data for field in required_fields):
            raise ValueError(f"Missing required fields. Must include: {', '.join(required_fields)}")

        # Можна додати логіку для дефолтних значень, якщо потрібно
        if 'nationality' not in data:
            data['nationality'] = "Unknown"

        return PlayerDAO.create(data)

    @staticmethod
    def get_all_players():
        return PlayerDAO.get_all()

    @staticmethod
    def get_player(player_id):
        return PlayerDAO.get_by_id(player_id)

    @staticmethod
    def update_player(player_id, data):
        return PlayerDAO.update(player_id, data)

    @staticmethod
    def delete_player(player_id):
        return PlayerDAO.delete(player_id)