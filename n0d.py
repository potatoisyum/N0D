import time
from typing import Any
import n0dDb

db_path = "n0d.db"

class N0D: 
    def __init__(self, db: n0dDb.Db):
        self.db = db
        

    def createEntry(
        self, 
        source: int | None, 
        name: str, 
        desc: str | None, 
        data: dict[str, Any], 
        user: n0dDb.User
    ) -> None: 
        if source is None: 
            self.createRoot(name, desc, data, user)
        else: 
            raise RuntimeError("WIP")

    def createRoot(
        self, 
        name: str, 
        desc: str | None, 
        data: dict[str, Any], 
        user: n0dDb.User
    ) -> int: 
        return self.db.addEntry(
            name = name, 
            desc = desc, 
            timestamp = time.time(), 
            source = None, 
            perms = [(user, "Owner")], 
            data = data
        )