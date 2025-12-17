from flask import Blueprint, jsonify, request
from my_project.auth.controller.card_controller import CardController

card_bp = Blueprint('cards', __name__)

@card_bp.route('', methods=['GET'])
def get_cards():
    cards = CardController.get_all_cards()
    return jsonify([c.to_dict() for c in cards])

@card_bp.route('/<int:card_id>', methods=['GET'])
def get_card(card_id):
    card = CardController.get_card(card_id)
    return jsonify(card.to_dict() if card else {})

@card_bp.route('', methods=['POST'])
def create_card():
    data = request.json
    try:
        card = CardController.create_card(data)
        return jsonify(card.to_dict()), 201
    except ValueError as e:
        return {"error": str(e)}, 400

@card_bp.route('/<int:card_id>', methods=['PUT'])
def update_card(card_id):
    data = request.json
    card = CardController.update_card(card_id, data)
    return jsonify(card.to_dict() if card else {})

@card_bp.route('/<int:card_id>', methods=['DELETE'])
def delete_card(card_id):
    card = CardController.delete_card(card_id)
    return jsonify({"deleted": bool(card)})





