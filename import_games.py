import os
import requests
from flask import Flask
from dotenv import load_dotenv
from models import db, Platform, Game
from config import PLATFORMS

load_dotenv()
API_KEY = os.getenv('RAWG_API_KEY')

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///games.db'
db.init_app(app)


def import_platform_games(platform, pages=2):
    for page in range(1, pages + 1):
        url = (
            f'https://api.rawg.io/api/games'
            f'?key={API_KEY}'
            f'&platforms={platform.rawg_id}'
            f'&page={page}'
            f'&page_size=40'
            f'&ordering=-rating'
        )
        response = requests.get(url)
        data = response.json()

        for game_data in data.get('results', []):
            existing = Game.query.filter_by(rawg_id=game_data['id']).first()

            if existing:
                if platform not in existing.platforms:
                    existing.platforms.append(platform)
                continue

            game = Game(
                rawg_id=game_data['id'],
                title=game_data['name'],
                released=game_data.get('released'),
                rating=game_data.get('rating'),
                background_image=game_data.get('background_image'),
            )
            game.platforms.append(platform)
            db.session.add(game)

        print(f'  Страница {page}: обработано {len(data.get("results", []))} игр')

    db.session.commit()


with app.app_context():
    db.drop_all()
    db.create_all()

    for platform_data in PLATFORMS:
        platform = Platform(rawg_id=platform_data['rawg_id'], name=platform_data['name'])
        db.session.add(platform)
        db.session.commit()

        print(f"Импортирую {platform.name}...")
        import_platform_games(platform)

    total_games = Game.query.count()
    print(f'\nГотово! Всего игр в базе: {total_games}')