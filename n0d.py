import sqlite3
import discord
import time

db_path = "n0d.db"
archive_path = "archive.db"

class user(): 
    def __init__(self, id: int):
        self.discordid = id

class effort(): 
    def __init__(self, name: str, desc: str, data: dict, perm: list):
        self.time = time.time() 
        self.data = data 
        self.name = name
        self.desc = desc
        self.perm = perm

class entry():
    def __init__(self, effort: effort, name: str, desc: str, data: dict, perm: list):
        self.time = time.time()
        self.effort = effort
        self.name = name
        self.desc = desc
        self.data = data
        self.perm = perm

class db():
    def __init__(self, path: str):
        self.path = path
        sql = [
            """CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY
            );""",
            """CREATE TABLE IF NOT EXISTS efforts (
            time REAL PRIMARY KEY,
            data TEXT CHECK (json_valid(data)),
            name TEXT,
            description TEXT,
            perm TEXT CHECK (json_valid(perm))
            );""",
            """CREATE TABLE IF NOT EXISTS entry (
            time REAL,
            effort REAL,
            name TEXT,
            description TEXT,
            data TEXT CHECK (json_valid(data)),
            perm TEXT CHECK (json_valid(perm)),

            FOREIGN KEY (effort) REFERENCES efforts(time)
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

    def addUser(self, user: user): 
        sql = '''INSERT OR IGNORE INTO users(user_id)'''
        try:
            with sqlite3.connect(self.path) as conn:
                cur = conn.cursor()
                cur.execute(sql, user.discordid)
                conn.commit() 
        except: 
            print("Failed to add a user to database.") 

    def addEffort(self, effort: effort): 
        sql = '''INSERT OR IGNORE INTO efforts(time, data, name, description, perm)'''
        try:
            with sqlite3.connect(self.path) as conn:
                cur = conn.cursor()
                cur.execute(sql, effort.time, effort.data, effort.name, effort.desc, effort.perm)
                conn.commit() 
        except: 
            print("Failed to add an effort to database.") 

    def addEntry(self, entry: entry): 
        sql = '''INSERT OR IGNORE INTO entrys(time, effort, data, name, description, perm)'''
        try:
            with sqlite3.connect(self.path) as conn:
                cur = conn.cursor()
                cur.execute(sql, entry.time, entry.effort, entry.data, entry.name, entry.desc, entry.perm)
                conn.commit() 
        except: 
            print("Failed to add an entry to database.") 

class bot():
    def __init__(self):
        pass

class main():
    def __init__(self):
        self.db = db(db_path) 
        self.archive = db(archive_path)

main()

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready(): 
    print(f'We have logged in as {client.user}')

@client.event 
async def on_message(message):
    if message.author == client.user: 
        return

    if message.content.startswith('$hello'): 
        await message.channel.send('Hello!')

with open("secret.txt", "r") as secret:
    client.run(secret.read()) 