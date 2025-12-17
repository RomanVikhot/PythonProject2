from my_project.auth.domain.goal import Goal
from my_project.utils import db

class GoalDAO:
    @staticmethod
    def get_all():
        return Goal.query.all()

    @staticmethod
    def get_by_id(goal_id):
        return Goal.query.get(goal_id)

        # === НОВИЙ МЕТОД ===
    @staticmethod
    def get_by_player_id(player_id):
        return Goal.query.filter_by(player_id=player_id).all()
        # ===================

    @staticmethod
    def create(goal_data):
        goal = Goal(**goal_data)
        db.session.add(goal)
        db.session.commit()
        return goal

    @staticmethod
    def update(goal_id, goal_data):
        goal = Goal.query.get(goal_id)
        if not goal:
            return None
        for key, value in goal_data.items():
            if hasattr(goal, key):
                setattr(goal, key, value)
        db.session.commit()
        return goal

    @staticmethod
    def delete(goal_id):
        goal = Goal.query.get(goal_id)
        if not goal:
            return None
        db.session.delete(goal)
        db.session.commit()
        return goal