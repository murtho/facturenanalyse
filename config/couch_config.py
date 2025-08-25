import os
from dotenv import load_dotenv

# Lees environment variabelen uit het .env bestand
load_dotenv()

class CouchConfig:
    def __init__(self):
        self.host = os.getenv("COUCH_HOST")
        self.port = os.getenv("COUCH_PORT")
        self.database = os.getenv("COUCH_DATABASE")
        self.user = os.getenv("COUCH_USER")
        self.password = os.getenv("COUCH_PASSWORD")

    def get_dictionary(self):
        return {
            "host": self.host,
            "port": self.port,
            "database": self.database,
            "user": self.user,
            "password": self.password
        }

    def get_url(self):
        return "http://{}:{}@{}:{}".format(self.user, self.password, self.host, self.port)