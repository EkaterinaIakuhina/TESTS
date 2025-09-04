# documents = [
#     {"type": "passport", "number": "2207 876234", "name": "Василий Гупкин"},
#     {"type": "invoice", "number": "11-2", "name": "Геннадий Покемонов"},
#     {"type": "insurance", "number": "10006", "name": "Аристарх Павлов"},
#     {"type": "driver license", "number": "5455 028765", "name": "Василий Иванов"},
# ]

# directories = {
#     '1': ['2207 876234', '11-2', '5455 028765'],
#     '2': ['10006'],
#     '3': []
# }


def get_name(doc_number, documents):
    for doc in documents:
        if doc['number'] == doc_number:
            return doc['name']
    else:
        return 'Документ не найден'


