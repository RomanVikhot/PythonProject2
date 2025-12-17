from flask import Blueprint, jsonify, request
from sqlalchemy import text
from my_project.utils import db  # Переконайтеся, що шлях до db правильний

lab_bp = Blueprint('lab', __name__, url_prefix='/api/lab')


# 1. Пакетна вставка: Додавання 10 суддів (Noname...)
# Відповідає SQL завданню 2.c
@lab_bp.route('/bulk-referees', methods=['POST'])
def bulk_referees():
    try:
        # Виклик процедури sp_bulk_insert_referees
        db.session.execute(text("CALL sp_bulk_insert_referees()"))
        db.session.commit()
        return jsonify({"message": "Успішно додано 10 тестових суддів"}), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500


# 2. Зв'язок M:M: Додавання гравця у склад на матч за прізвищем
# Відповідає SQL завданню 2.b
@lab_bp.route('/link-lineup', methods=['POST'])
def link_lineup():
    # Очікуємо JSON: {"match_id": 1, "lastname": "Шапаренко"}
    data = request.json

    try:
        # Виклик процедури sp_add_player_to_lineup(:match_id, :lastname)
        db.session.execute(
            text("CALL sp_add_player_to_lineup(:m, :p)"),
            {"m": data.get('match_id'), "p": data.get('lastname')}
        )
        db.session.commit()
        return jsonify(
            {"message": f"Гравця {data.get('lastname')} додано до складу матчу №{data.get('match_id')}"}), 200
    except Exception as e:
        db.session.rollback()
        # Тут можна ловити помилку "Гравця не знайдено", яку викидає SQL
        return jsonify({"error": str(e)}), 400


# 3. Виклик функції через процедуру (Середня кількість голів)
# Відповідає SQL завданню 2.d
@lab_bp.route('/avg-goals', methods=['GET'])
def get_avg_goals():
    try:
        # Виклик процедури sp_show_avg_goals, яка всередині викликає функцію fn_get_avg_goals
        result = db.session.execute(text("CALL sp_show_avg_goals()"))

        # Отримуємо перше значення з першого рядка
        row = result.fetchone()
        val = row[0] if row else 0

        return jsonify({"average_goals_per_match": float(val)}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# 4. Виклик курсора (Динамічні бекап-таблиці гравців)
# Відповідає SQL завданню 2.e
@lab_bp.route('/run-cursor', methods=['POST'])
def run_cursor():
    try:
        # Виклик процедури sp_cursor_split_players
        # Вона створює дві таблиці з timestamp (players_backup_1_...) і розкидає дані
        result = db.session.execute(text("CALL sp_cursor_split_players()"))

        # Отримуємо повідомлення, яке повертає процедура (SELECT ... AS Result)
        row = result.fetchone()
        message = row[0] if row else "Курсор відпрацював"

        db.session.commit()
        return jsonify({"message": message}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500


# =========================================================
# БОНУС: Параметризована вставка (INSERT) - Новий тренер
# Відповідає SQL завданню 2.a
# =========================================================
@lab_bp.route('/add-coach', methods=['POST'])
def add_coach():
    # Очікуємо JSON: {"first_name": "Jose", "last_name": "Mourinho", "nationality": "Portugal", "dob": "1963-01-26"}
    data = request.json

    try:
        db.session.execute(
            text("CALL sp_add_coach(:fn, :ln, :nat, :dob)"),
            {
                "fn": data['first_name'],
                "ln": data['last_name'],
                "nat": data['nationality'],
                "dob": data['dob']
            }
        )
        db.session.commit()
        return jsonify({"message": "Нового тренера успішно додано"}), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500


@lab_bp.route('/add-rumor', methods=['POST'])
def add_rumor():
    # Очікуємо JSON: {"player_id": 1, "club": "Chelsea", "fee": 50.0}
    data = request.json

    try:
        # Спроба вставки в таблицю transfer_rumors
        # Якщо player_id невірний, тригер викине помилку, і ми потрапимо в 'except'
        db.session.execute(
            text("INSERT INTO transfer_rumors (player_id, interested_club, transfer_fee) VALUES (:pid, :club, :fee)"),
            {"pid": data.get('player_id'), "club": data.get('club'), "fee": data.get('fee')}
        )
        db.session.commit()
        return jsonify({"message": f"Чутка про трансфер успішно додана для Player ID {data.get('player_id')}"}), 201

    except Exception as e:
        db.session.rollback()
        # Повертаємо помилку від бази даних (від тригера)
        return jsonify({"error": str(e)}), 400