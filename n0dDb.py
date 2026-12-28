import sqlite3
from contextlib import contextmanager
from typing import Any, Generator


class User(): 
    def __init__(
            self, 
            id: int, 
            discord_id: int | None
        ) -> None:
        self.id = id
        self.discord_id = discord_id

    def __str__(self) -> str:
        return(
            f'''id: {self.id}\ndiscord_id: {self.discord_id}'''
        )


class Entry():
    def __init__(
            self, 
            id: int, 
            timestamp: float, 
            source: int | None, 
            name: str, 
            desc: str | None, 
            data: dict[str, str], 
            perm: list[tuple[User,str]]
        ) -> None:
        self.id = id
        self.timestamp = timestamp
        self.source = source
        self.name = name
        self.desc = desc
        self.data = data
        self.perm = perm

    def __str__(self) -> str:
        return(
            f'''id: {self.id}
            name: {self.name}
            desc: {self.desc}
            timestamp: {self.timestamp}
            source: {self.source}
            data: {self.data}
            perm: {[(u.id, p) for u, p in self.perm]}'''
        )


class Db():
    EVERYONEID = 1

    def __init__(self, path: str) -> None:
        self.path = path
        try:
            with self.connect() as c:  
                with open('n0dschema.sql', 'r') as s: 
                    c.executescript(s.read())
                u = c.execute('SELECT discord_id FROM users WHERE id = ?', (self.EVERYONEID,)).fetchone()
                if u is None or u[0] is not None: raise RuntimeError("Everyone user failed to initialize.")
        except OSError as o:
            print("Failed to find n0dschema.sql", o)
            raise
        except sqlite3.Error as e:
            print("Failed to open database:", e)
            raise

    @contextmanager
    def connect(self) -> Generator[sqlite3.Connection, None, None]:
        c = sqlite3.connect(self.path)
        try:
            c.execute("PRAGMA foreign_keys = ON")
            with c:
                yield c
        finally: 
            c.close()

    def addUser(self, discord_id: int) -> None: 
        if discord_id is None:
            raise ValueError("discord_id is None")
        try:
            with self.connect() as c:
                c.execute('INSERT OR IGNORE INTO users(discord_id) VALUES(?)', (discord_id,))
        except sqlite3.Error as e:
            print("Failed to add user:", e)
            raise

    def getUser(self, 
        key: str, 
        value
    ) -> User | None: 
        if key not in ('id', 'discord_id'): 
            raise ValueError("Invalid user lookup key")
        
        try:
            with self.connect() as c:
                u = c.execute(f'SELECT * FROM users WHERE {key} = ?', (value,)).fetchone()
                if u is None: 
                    return None
                return User(
                    id = u[0],
                    discord_id = u[1]
                )
        except sqlite3.Error as e:
            print("Failed to open database:", e)
            raise

    def addPermission(
        self, 
        c: sqlite3.Connection, 
        entry_id: int, 
        user_id: int, 
        permission: str
    ) -> None:
        c.execute(
            'INSERT INTO permissions(entry_id, user_id, permission) VALUES(?, ?, ?)', 
            (entry_id, user_id, permission)
        )

    def addModifier(
        self, 
        c: sqlite3.Connection, 
        entry_id: int, 
        key: str, 
        value: str
    ) -> None:
        c.execute(
            'INSERT INTO modifiers(entry_id, key, value) VALUES(?, ?, ?)', 
            (entry_id, key, value)
        )

    def addEntry(
        self, 
        name: str, 
        desc: str | None, 
        timestamp: float, 
        source: int | None, 
        perms: list[tuple[User,str]], 
        data: dict[str, str]
    ) -> int: 
        try:
            with self.connect() as c: 
                cur = c.execute(
                    'INSERT INTO entries(name, description, timestamp, source) VALUES(?, ?, ?, ?)', 
                    (name, desc, timestamp, source)
                )
                id = cur.lastrowid 
                if id is None:
                    raise RuntimeError("Failed to obtain entry ID")
                for user, permissions in perms: 
                    self.addPermission(c, id, user.id, permissions)
                for key , value in data.items(): 
                    self.addModifier(c, id, key, value)
                return id
        except sqlite3.Error as e:
            print("Failed to add entry:", e)
            raise

    def getEntry(
        self,
        id: int
    ) -> Entry | None: 
        try:
            with self.connect() as c:
                entry = c.execute('SELECT * FROM entries WHERE id = ?', (id,)).fetchone()
                if entry is None:
                    return None
                
                p = c.execute(
                    '''SELECT users.id, users.discord_id, permissions.permission
                    FROM permissions 
                    JOIN users ON permissions.user_id = users.id
                    WHERE permissions.entry_id = ?''', (id,)).fetchall()
                perms = [(User(user_id, discord_id), permission) for user_id, discord_id, permission in p]
                
                d = c.execute('SELECT key, value FROM modifiers WHERE entry_id = ?', (id,)).fetchall()

                return Entry(
                    id = id, 
                    timestamp = entry[3],
                    source = entry[4], 
                    name = entry[1], 
                    desc = entry[2], 
                    data = dict(d), 
                    perm = perms
                )
        except sqlite3.Error as e:
            print("Failed to open database:", e)
            raise

    def setModifier(
        self,
        entry_id: int, 
        key: str, 
        value: str
    ) -> None: 
        if not isinstance(value, str): 
            raise ValueError("Invalid value.")
        try:
            with self.connect() as c: 
                c.execute(
                    '''INSERT INTO modifiers(value, key, entry_id) 
                    VALUES(?, ?, ?) 
                    ON CONFLICT(entry_id, key)
                    DO UPDATE
                    SET value = excluded.value''', 
                    (value, key, entry_id)
                )
        except sqlite3.Error as e:
            print("Failed to set modifier:", e)
            raise
                
    def setPermission(
            self, 
            entry_id: int, 
            user_id: int, 
            permission: str
    ) -> None: 
        try: 
            with self.connect() as c:
                c.execute(
                    '''INSERT INTO permissions(permission, user_id, entry_id)
                    VALUES(?, ?, ?)
                    ON CONFLICT(entry_id, user_id)
                    DO UPDATE SET permission = excluded.permission''', 
                    (permission, user_id, entry_id)
                )
        except sqlite3.Error as e: 
            print("Failed to set permission", e)
            raise

    def modifyEntry(
        self, 
        entry_id: int, 
        key: str, 
        value: Any
    ) -> None:
        keys = {
            'name': 'name', 
            'desc': 'description', 
            'timestamp': 'timestamp', 
            'source': 'source' 
        }
        if key not in keys: 
            raise ValueError(f"Invalid key: {key}")

        try:
            with self.connect() as c: 
                cur = c.execute(
                    f'''UPDATE entries
                    SET {keys[key]} = ?
                    WHERE id = ?''', 
                    (value, entry_id)
                )
                if cur.rowcount == 0:
                    raise ValueError(f"Entry {entry_id} doesn't exist")
        except sqlite3.Error as e:
            print("Failed to modify entry:", e)
            raise

    def getPermission(
        self, 
        entry_id: int, 
        user_id: int
    ) -> str | None:
        try:
            with self.connect() as c:
                r = c.execute(
                    '''SELECT permission FROM permissions 
                    WHERE entry_id = ? AND user_id IN (?, ?)
                    ORDER BY CASE WHEN user_id = ? THEN 0 ELSE 1 END''',
                    (entry_id, self.EVERYONEID, user_id, user_id)
                ).fetchone()
                return r[0] if r else None
        except sqlite3.Error as e:
            print("Failed to get permission:", e)
            raise

    def getPermissions(
        self, 
        user_id: int
    ) -> list[tuple[int, str]]:
        try:
            with self.connect() as c:
                r = dict(c.execute(
                    'SELECT entry_id, permission FROM permissions WHERE user_id = ?',
                    (self.EVERYONEID,)
                ).fetchall())
                r.update((c.execute(
                    'SELECT entry_id, permission FROM permissions WHERE user_id = ?', 
                    (user_id,)
                ).fetchall()))
                return list(r.items())
        except sqlite3.Error as e:
            print("Failed to get permissions:", e)
            raise