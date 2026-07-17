from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# Промежуточная таблица связи "игра — платформа"
game_platforms = db.Table('game_platforms',
    db.Column('game_id', db.Integer, db.ForeignKey('games.id'), primary_key=True),
    db.Column('platform_id', db.Integer, db.ForeignKey('platforms.id'), primary_key=True)
)


class Platform(db.Model):
    __tablename__ = 'platforms'

    id = db.Column(db.Integer, primary_key=True)
    rawg_id = db.Column(db.Integer, unique=True, nullable=False)
    name = db.Column(db.String(50), nullable=False)


class Game(db.Model):
    __tablename__ = 'games'

    id = db.Column(db.Integer, primary_key=True)
    rawg_id = db.Column(db.Integer, unique=True, nullable=False)
    title = db.Column(db.String(200), nullable=False)
    released = db.Column(db.String(20))
    rating = db.Column(db.Float)
    background_image = db.Column(db.String(500))

    platforms = db.relationship('Platform', secondary=game_platforms, backref='games')