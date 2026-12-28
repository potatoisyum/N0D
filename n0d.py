import time
import n0dDb

DB_PATH = "n0d.db"

class N0D: 
    def __init__(self, uid: int):
        self.db = n0dDb.Db(DB_PATH)
        self.user = self.db.getUser('discord_id', uid)
        
    def createEntry(
        self, 
        source: int | None, 
        name: str, 
        desc: str | None, 
        data: dict[str, str]
    ) -> None: 
        if source is None: 
            self.createRoot(name, desc, data)
        else: 
            raise RuntimeError("WIP")

    def createRoot(
        self, 
        name: str, 
        desc: str | None, 
        data: dict[str, str]
    ) -> int: 
        return self.db.addEntry(
            name = name, 
            desc = desc, 
            timestamp = time.time(), 
            source = None, 
            perms = [(self.user, "Owner")], 
            data = data 
        )

    def verifyPermission(
        self,
        entry_id: int,
        perm: str
    ) -> bool:
        if self.db.getPermission(entry_id, self.user.id) == perm:
            return True
        return False

    def listPermissions(
        self
    ) -> list[tuple[int, str]]:
        return self.db.getPermissions(self.user.id) 