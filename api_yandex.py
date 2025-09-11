import requests
import os
from dotenv import load_dotenv
from config import YD_URL

load_dotenv()

def create_new_folder(yd_url, ydtoken, name):
    '''
    Создает папку на ЯндексДиске 

    Args:
        yd_url: базовая ссылка на яндекс диск
        yd_token: Oathtoken ЯД
        name: название папки, которую необходимо создать

    Return:
        Код статуса HTTP или сообщение об ошибке
    '''

    params = {'path': name}
    create_url = f'{yd_url}/v1/disk/resources'
    headers = {'Authorization': f'OAuth {ydtoken}'}

    try:
        response = requests.put(create_url, params=params, headers=headers)
        status = response.status_code
        if status == 201:
            return status
        elif status == 409:
            return 'Такая папка уже создана'
        elif status == 401:
            return 'Некорректный токен'
    except requests.exceptions.ConnectionError as e:
        return 'Не удалось подключиться к ЯД'
    except Exception as e:
        raise e
    

    

    
