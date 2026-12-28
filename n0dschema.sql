CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY, 
    discord_id INTEGER UNIQUE
);

CREATE TABLE IF NOT EXISTS entries (
    id INTEGER PRIMARY KEY, 
    name TEXT NOT NULL, 
    description TEXT,
    timestamp REAL NOT NULL, 
    source INT,

    FOREIGN KEY (source) REFERENCES entries(id), 
    CHECK (source IS NULL OR source != id)
); 

CREATE TABLE IF NOT EXISTS permissions (
    entry_id INTEGER NOT NULL,
    user_id INTEGER NOT NULL,
    permission TEXT NOT NULL,

    PRIMARY KEY (entry_id, user_id),

    FOREIGN KEY (entry_id) REFERENCES entries(id),
    FOREIGN KEY (user_id) REFERENCES users(id)
);

CREATE TABLE IF NOT EXISTS modifiers (
    entry_id INTEGER NOT NULL,
    key TEXT NOT NULL,
    value TEXT NOT NULL,

    PRIMARY KEY (entry_id, key), 
    FOREIGN KEY (entry_id) REFERENCES entries(id)
);

INSERT OR IGNORE INTO users(id, discord_id) VALUES(1, NULL); 