import sqlite3
import time
import json

class User(): 
    def __init__(self, id: int) -> None:
        self.discordid = id

class Effort(): 
    def __init__(self, timestamp: float, name: str, desc: str, data: dict, perm: list) -> None:
        self.timestamp = timestamp
        self.data = data 
        self.name = name
        self.desc = desc
        self.perm = perm

class Entry():
    def __init__(self, timestamp: float, effort: Effort, name: str, desc: str, data: dict, perm: list) -> None:
        self.timestamp = timestamp
        self.effort = effort
        self.name = name
        self.desc = desc
        self.data = data
        self.perm = perm

class Db():
    def __init__(self, path: str) -> None:
        self.path = path
        sql = [
            """CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY
            );""",
            """CREATE TABLE IF NOT EXISTS efforts (
            timestamp REAL PRIMARY KEY,
            name TEXT,
            description TEXT,
            data TEXT CHECK (json_valid(data)),
            perm TEXT CHECK (json_valid(perm))
            );""",
            """CREATE TABLE IF NOT EXISTS entrys (
            timestamp REAL,
            effort REAL,
            name TEXT,
            description TEXT,
            data TEXT CHECK (json_valid(data)),
            perm TEXT CHECK (json_valid(perm)),

            FOREIGN KEY (effort) REFERENCES efforts(timestamp)
            );"""
        ]
        try: 
            with sqlite3.connect(self.path) as conn: 
                cur = conn.cursor()
                for s in sql:
                    cur.execute(s)
                conn.commit()
        except sqlite3.OperationalError as e:
            print("Failed to open database:", e)

    def addUser(self, user: User) -> None: 
        sql = '''INSERT OR IGNORE INTO users(user_id)'''
        try:
            with sqlite3.connect(self.path) as conn:
                cur = conn.cursor()
                cur.execute(sql, user.discordid)
                conn.commit() 
        except sqlite3.OperationalError as e:
            print("Failed to open database:", e) 

    def addEffort(self, effort: Effort) -> None: 
        sql = '''INSERT OR IGNORE INTO efforts(timestamp, data, name, description, perm) VALUES (?, ?, ?, ?, ?)'''
        try:
            with sqlite3.connect(self.path) as conn:
                cur = conn.cursor()
                cur.execute(sql, effort.timestamp, effort.data, effort.name, effort.desc, effort.perm)
                conn.commit() 
        except sqlite3.OperationalError as e:
            print("Failed to open database:", e)

    def addEntry(self, entry: Entry) -> None: 
        sql = '''INSERT OR IGNORE INTO entrys(timestamp, effort, data, name, description, perm) VALUES (?, ?, ?, ?, ?, ?)'''
        try:
            with sqlite3.connect(self.path) as conn:
                cur = conn.cursor()
                cur.execute(sql, entry.timestamp, entry.effort, entry.data, entry.name, entry.desc, entry.perm)
                conn.commit() 
        except sqlite3.OperationalError as e:
            print("Failed to open database:", e)

    def getUser(self, id: int) -> User:
        sql = '''SELECT * FROM users WHERE user_id = ?, VALUES (?)'''
        try: 
            with sqlite3.connect(self.path) as conn:
                cur = conn.execute(sql, (id,))
                row = cur.fetchone()
                if row is None:
                    return None
                return Effort(
                    timestamp = row[0],
                    name = row[1],
                    desc = row[2],
                    data = json.loads(row[3]),
                    perm = json.loads(row[4])
                )
        except sqlite3.OperationalError as e:
            print("Failed to open database:", e)

    def getEffort(self, timestamp: float) -> Effort: 
        sql = '''SELECT * FROM efforts WHERE timestamp = ?'''
        try:
            with sqlite3.connect(self.path) as conn:
                cur = conn.execute(sql, ((timestamp,)))
                row = cur.fetchone()
                if row is None:
                    return None
                return Entry(
                    timestamp = row[0],
                    effort = row[1], 
                    name = row[2],
                    desc = row[3],
                    data = json.loads(row[4]),
                    perm = json.loads(row[5])
                )
        except sqlite3.OperationalError as e:
            print("Failed to open database:", e)

    def getEntry(self, timestamp: float) -> Entry: 
        sql = '''SELECT * FROM entry WHERE timestamp = ?'''
        try:
            with sqlite3.connect(self.path) as conn:
                cur = conn.execute(sql, ((timestamp,)))
                row = cur.getchone()
                if row is None: 
                    return None
                return Entry(**dict(row))
        except sqlite3.OperationalError as e:
            print("Failed to open database:", e)