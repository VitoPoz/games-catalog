from flask import Flask, render_template, request
from models import db, Platform, Game

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///games.db'
db.init_app(app)


@app.route('/')
def index():
    platform_filter = request.args.get('platform', type=int)
    search_query = request.args.get('search', '')

    query = Game.query

    if platform_filter:
        query = query.filter(Game.platforms.any(id=platform_filter))

    if search_query:
        query = query.filter(Game.title.ilike(f'%{search_query}%'))

    games = query.order_by(Game.rating.desc()).all()
    platforms = Platform.query.all()

    return render_template('index.html', games=games, platforms=platforms,
                            selected_platform=platform_filter, search_query=search_query)


@app.route('/game/<int:game_id>')
def game_detail(game_id):
    game = Game.query.get_or_404(game_id)
    return render_template('game_detail.html', game=game)


if __name__ == '__main__':
    app.run(debug=True)