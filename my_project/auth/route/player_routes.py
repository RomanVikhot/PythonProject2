from flask import Blueprint, jsonify, request
from my_project.auth.controller.player_controller import PlayerController

# Створюємо Blueprint для гравців
player_bp = Blueprint('players', __name__, url_prefix='/api/players')



# === НОВИЙ РОУТ ДЛЯ СТАТИСТИКИ ===
@player_bp.route('/full-stats', methods=['GET'])
def get_full_stats():
    # Цей метод поверне гравців з вкладеними масивами голів та карток
    return jsonify(PlayerController.get_players_full_stats())
# =================================

@player_bp.route('', methods=['GET'])
def get_players():
    players = PlayerController.get_all_players()
    return jsonify([p.to_dict() for p in players])

@player_bp.route('/<int:player_id>', methods=['GET'])
def get_player(player_id):
    player = PlayerController.get_player(player_id)
    return jsonify(player.to_dict() if player else {})

@player_bp.route('', methods=['POST'])
def create_player():
    data = request.json
    try:
        player = PlayerController.create_player(data)
        return jsonify(player.to_dict()), 201
    except ValueError as e:
        return {"error": str(e)}, 400

@player_bp.route('/<int:player_id>', methods=['PUT'])
def update_player(player_id):
    data = request.json
    player = PlayerController.update_player(player_id, data)
    return jsonify(player.to_dict() if player else {})

@player_bp.route('/<int:player_id>', methods=['DELETE'])
def delete_player(player_id):
    player = PlayerController.delete_player(player_id)
    return jsonify({"deleted": bool(player)})
