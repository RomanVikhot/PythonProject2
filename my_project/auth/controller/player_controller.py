from my_project.auth.dao.player_dao import PlayerDAO
from my_project.auth.dao.goal_dao import GoalDAO
from my_project.auth.dao.card_dao import CardDAO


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

        # === НОВИЙ МЕТОД: ПОВНА СТАТИСТИКА (M:M) ===
    @staticmethod
    def get_players_full_stats():
            players = PlayerDAO.get_all()
            result = []

            for player in players:
                player_data = player.to_dict()

                # 1. Отримуємо голи цього гравця через GoalDAO
                goals = GoalDAO.get_by_player_id(player.player_id)
                player_data['goals_history'] = [
                    {
                        "goal_id": g.goal_id,
                        "minute": f"{g.minute_of_goal}'",
                        "type": "Penalty" if g.is_penalty else "Goal"
                    }
                    for g in goals
                ]

                # 2. Отримуємо картки цього гравця через CardDAO
                cards = CardDAO.get_by_player_id(player.player_id)
                player_data['cards_history'] = [
                    {
                        "card_id": c.card_id,
                        "minute": f"{c.minute_of_card}'",
                        "type": c.card_type
                    }
                    for c in cards
                ]

                result.append(player_data)

            return result