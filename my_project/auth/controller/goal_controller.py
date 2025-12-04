from sqlalchemy.exc import IntegrityError
from my_project.auth.dao.goal_dao import GoalDAO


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