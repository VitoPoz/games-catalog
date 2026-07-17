import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv('RAWG_API_KEY')

response = requests.get(f'https://api.rawg.io/api/platforms?key={API_KEY}')
data = response.json()

for platform in data['results']:
    print(platform['id'], '-', platform['name'])