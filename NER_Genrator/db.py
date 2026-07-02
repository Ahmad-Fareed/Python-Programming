import json
from unicodedata import name

class DataBase:
    def __init__(self):
        self.users_file = 'D:\\Coding\\Python Programming\\NER_Genrator\\users.json'


    def insert(self, username, email, password):
        with open(self.users_file, 'r') as rf:
            users = json.load(rf)
            if email in users:
                return 0
            else:
                users[email] = [username, password]


        with open(self.users_file, 'w') as wf:
                json.dump(users, wf)
                return 1
        
    def get_user(self, email, password):
        with open(self.users_file, 'r') as rf:
            users = json.load(rf)
            if email in users:
                if users[email][1] == password:
                    return 1
                else:
                    return 0
            else:
                return 0