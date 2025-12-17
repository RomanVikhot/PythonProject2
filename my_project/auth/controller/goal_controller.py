from sqlalchemy.exc import IntegrityError
from my_project.auth.dao.goal_dao import GoalDAO
from my_project.auth.dao.player_dao import PlayerDAO


class GoalController:
    @staticmethod
    def create_goal(data):
        # ... ваші перевірки полів ...
        required_fields = ['match_id', 'player_id', 'team_id', 'minute_of_goal']
        if not all(field in data for field in required_fields):
            raise ValueError(f"Missing required fields. Must include: {', '.join(required_fields)}")

        try:
            return GoalDAO.create(data)
        except IntegrityError as e:
            # Цей блок спрацює, якщо ви вказали ID гравця/матчу/команди, яких не існує
            raise ValueError("Foreign key violation: referenced match, player, or team does not exist.")

        # Встановлення дефолтних значень, якщо їх немає
        if 'is_penalty' not in data:
            data['is_penalty'] = False
        if 'is_own_goal' not in data:
            data['is_own_goal'] = False

        return GoalDAO.create(data)

    @staticmethod
    def get_all_goals():
        return GoalDAO.get_all()

    @staticmethod
    def get_goal(goal_id):
        return GoalDAO.get_by_id(goal_id)

    @staticmethod
    def update_goal(goal_id, data):
        return GoalDAO.update(goal_id, data)

    @staticmethod
    def delete_goal(goal_id):
        return GoalDAO.delete(goal_id)

        # === НОВИЙ МЕТОД: ГОЛИ З ІМЕНАМИ (M:1) ===
    @staticmethod
    def get_goals_with_players():
            goals = GoalDAO.get_all()
            result = []

            for goal in goals:
                goal_data = goal.to_dict()

                # Шукаємо гравця по ID
                player = PlayerDAO.get_by_id(goal.player_id)

                if player:
                    goal_data['player_name'] = f"{player.first_name} {player.last_name}"
                else:
                    goal_data['player_name'] = "Unknown Player"

                result.append(goal_data)

            return result

    @staticmethod
    def get_goals_with_players():
        goals = GoalDAO.get_all()
        result = []

        for goal in goals:
            goal_data = goal.to_dict()

            # Знаходимо гравця, щоб дізнатися ім'я
            player = PlayerDAO.get_by_id(goal.player_id)

            # Додаємо дані про гравця прямо в об'єкт голу
            if player:
                goal_data['player_info'] = {
                    "id": player.player_id,
                    "full_name": f"{player.first_name} {player.last_name}",
                    "team_id": player.team_id
                }
            else:
                goal_data['player_info'] = "Невідомий гравець"

            result.append(goal_data)

        return result

    @staticmethod
    def get_goals_with_players():
        goals = GoalDAO.get_all()
        result = []

        for goal in goals:
            goal_data = goal.to_dict()

            # Знаходимо гравця, щоб дізнатися ім'я
            player = PlayerDAO.get_by_id(goal.player_id)

            # Додаємо дані про гравця прямо в об'єкт голу
            if player:
                goal_data['player_info'] = {
                    "id": player.player_id,
                    "full_name": f"{player.first_name} {player.last_name}",
                    "team_id": player.team_id
                }
            else:
                goal_data['player_info'] = "Невідомий гравець"

            result.append(goal_data)

        return result