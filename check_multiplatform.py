from flask import Flask
from models import db, Game

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///games.db'
db.init_app(app)

with app.app_context():
    multiplatform_games = [g for g in Game.query.all() if len(g.platforms) > 1]

    print(f'Игр на нескольких платформах: {len(multiplatform_games)}')
    for game in multiplatform_games:
        platform_names = ', '.join(p.name for p in game.platforms)
        print(f'  {game.title} — {platform_names}')