import time
import n0dDb
from n0dObjects import Entry, User

DB_PATH = "n0d.db"

class N0D: 
    def __init__(self, uid: int):
        self.db = n0dDb.Db(DB_PATH)
        self.user = self.db.getUser('discord_id', uid)
        if self.user is None:
            self.db.addUser(uid)
            self.user = self.db.getUser('discord_id', uid)
            if self.user is None: 
                raise RuntimeError("Unable to add user:", uid)
    
    def createEntry(
        self, 
        source: int | None, 
        name: str, 
        desc: str | None, 
        data: dict[str, str]
    ) -> int: 
        if source is not None and self.fetchPermission(source) is None:
            raise PermissionError("No permission")
        else: 
            return self.db.addEntry(
                name = name, 
                desc = desc, 
                timestamp = time.time(), 
                source = source,
                perms = [(self.user, "Owner")], 
                data = data 
            )

    def fetchPermission(
        self,
        entry_id: int
    ) -> str | None:
        return self.db.getPermission(entry_id, self.user.id)

    def listPermissions(self) -> list[tuple[int, str]]:
        return self.db.getPermissions(self.user.id) 

    def fetchEntry(self, entry_id: int) -> Entry | None:
        if self.fetchPermission(entry_id) is not None:
            return self.db.getEntry(entry_id)
        else: 
            return None

    def listEntriesByPerm(self, perm: str) -> list[Entry]:
        return [a for e in self.listPermissions() if (e[1] == perm) and (a := self.fetchEntry(e[0])) is not None]

    def listChildren(self, entry_id: int) -> list[Entry]:
        return [a for e in self.db.getChildren(entry_id) if (a := self.fetchEntry(e)) is not None]