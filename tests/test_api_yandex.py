import pytest
from api_yandex import create_new_folder
from dotenv import load_dotenv
from config import YD_URL, NOTYDURL, NOTYDTOKEN
import os

load_dotenv()

YDTOKEN = os.getenv('YDTOKEN')



@pytest.mark.parametrize(
    'url, token, name_folder, result',
    (
        (YD_URL, YDTOKEN, 'new', 201), 
        (YD_URL,  YDTOKEN, 'new', 'Такая папка уже создана')
        
    )
)
def test_response_create_folder(url, token, name_folder, result):
    assert create_new_folder(url, token, name_folder) == result

#негативные тесты
def test_not_correct_url_raise_error():
    assert create_new_folder(NOTYDURL, YDTOKEN, 'somename') == 'Не удалось подключиться к ЯД'

def test_not_correct_token_raise_error():
    assert create_new_folder(YD_URL, NOTYDTOKEN, 'somename') == 'Некорректный токен'





