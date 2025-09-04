import requests
import os
from dotenv import load_dotenv
from config import YD_URL

load_dotenv()

YDTOKEN = os.getenv('YDTOKEN')

def create_new_folder(yd_url, ydtoken, name):

    params = {'path': name}
    create_url = f'{yd_url}/v1/disk/resources'
    ydtoken = YDTOKEN
    headers = {'Authorization': f'OAuth {YDTOKEN}'}
    try:
        response = requests.put(create_url, params=params, headers=headers)
        return response.status_code
    except Exception as e:
        raise Exception('Не удалось подключить к ЯД')