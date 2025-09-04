import pytest
from secretory import get_name
from random import randint


@pytest.fixture
def secretory_book():
    secretory_book = []

    def _add(docs, document_type, number, name):
        new_doc = {'type': document_type, 'number': number, 'name': name}
        docs.append(new_doc)

    _add(secretory_book, "passport",  "2207 876234", "Василий Гупкин"),
    _add(secretory_book, "invoice",  "11-2", "Геннадий Покемонов"),
    _add(secretory_book, "insurance", "10006", "Аристарх Павлов"),
    _add(secretory_book, "driver license",  "5455 028765",  "Василий Иванов")

    return secretory_book


@pytest.mark.parametrize(
    'doc_namber, name',
    (
        ('11-2', 'Геннадий Покемонов'),
        ('10006', "Аристарх Павлов"),
        ('000-60', 'Документ не найден')
    )

)
def test_get_name_correct(secretory_book, doc_namber, name):
    book = secretory_book
    assert get_name(doc_namber, book) == name
