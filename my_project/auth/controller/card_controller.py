from my_project.auth.dao.card_dao import CardDAO


class CardController:
    @staticmethod
    def create_card(data):
        # Перевірка обов'язкових полів
        required_fields = ['match_id', 'player_id', 'team_id', 'card_type', 'minute_of_card']
        if not all(field in data for field in required_fields):
            raise ValueError(f"Missing required fields. Must include: {', '.join(required_fields)}")

        # Можна додати перевірку на правильність типу картки
        valid_types = ['Yellow', 'Red']
        if data['card_type'] not in valid_types:
            raise ValueError(f"Invalid card_type. Must be one of: {', '.join(valid_types)}")

        return CardDAO.create(data)

    @staticmethod
    def get_all_cards():
        return CardDAO.get_all()

    @staticmethod
    def get_card(card_id):
        return CardDAO.get_by_id(card_id)

    @staticmethod
    def update_card(card_id, data):
        return CardDAO.update(card_id, data)

    @staticmethod
    def delete_card(card_id):
        return CardDAO.delete(card_id)




