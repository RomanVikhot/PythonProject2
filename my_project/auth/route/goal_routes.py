from flask import Blueprint, jsonify, request
from my_project.auth.controller.goal_controller import GoalController

goal_bp = Blueprint('goals', __name__)

# === НОВИЙ РОУТ ДЛЯ РОЗШИРЕНОГО СПИСКУ ===
@goal_bp.route('/with-players', methods=['GET'])
def get_goals_expanded():
    # Цей метод поверне голи разом з іменами гравців
    return jsonify(GoalController.get_goals_with_players())
# =========================================


@goal_bp.route('', methods=['GET'])
def get_goals():
    goals = GoalController.get_all_goals()
    return jsonify([g.to_dict() for g in goals])

@goal_bp.route('/<int:goal_id>', methods=['GET'])
def get_goal(goal_id):
    goal = GoalController.get_goal(goal_id)
    return jsonify(goal.to_dict() if goal else {})

@goal_bp.route('', methods=['POST'])
def create_goal():
    data = request.json
    try:
        goal = GoalController.create_goal(data)
        return jsonify(goal.to_dict()), 201
    except ValueError as e:
        return {"error": str(e)}, 400

@goal_bp.route('/<int:goal_id>', methods=['PUT'])
def update_goal(goal_id):
    data = request.json
    goal = GoalController.update_goal(goal_id, data)
    return jsonify(goal.to_dict() if goal else {})

@goal_bp.route('/<int:goal_id>', methods=['DELETE'])
def delete_goal(goal_id):
    goal = GoalController.delete_goal(goal_id)
    return jsonify({"deleted": bool(goal)})


