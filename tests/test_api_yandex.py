import pytest 
from api_yandex import create_new_folder
from dotenv import load_dotenv
from config import YD_URL
import os

load_dotenv()

YDTOKEN = os.getenv('YDTOKEN')

def test_response_create_folder():
    assert create_new_folder(YD_URL, YDTOKEN, 'name') == 201


def test_response_create_existing_folder():
    assert create_new_folder(YD_URL, YDTOKEN, 'name') == 409 