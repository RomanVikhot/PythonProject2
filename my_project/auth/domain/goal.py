from my_project.utils import db

class Goal(db.Model):
    __tablename__ = 'goals'

    goal_id = db.Column(db.Integer, primary_key=True)
    match_id = db.Column(db.Integer, nullable=False)
    player_id = db.Column(db.Integer, nullable=False)
    team_id = db.Column(db.Integer, nullable=False)
    minute_of_goal = db.Column(db.Integer, nullable=False)
    is_penalty = db.Column(db.Boolean, default=False, nullable=False)
    is_own_goal = db.Column(db.Boolean, default=False, nullable=False)
    assist_player_id = db.Column(db.Integer, nullable=True)

    def to_dict(self):
        return {
            "goal_id": self.goal_id,
            "match_id": self.match_id,
            "player_id": self.player_id,
            "team_id": self.team_id,
            "minute_of_goal": self.minute_of_goal,
            "is_penalty": self.is_penalty,
            "is_own_goal": self.is_own_goal,
            "assist_player_id": self.assist_player_id
        }