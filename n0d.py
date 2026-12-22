import time
import n0dDb

db_path = "n0d.db"

class N0D: 
    def __init__(self, db: n0dDb.Db):
        self.db = db
        

    def addEntry(self, entry: n0dDb.Entry) -> None: 
        pass