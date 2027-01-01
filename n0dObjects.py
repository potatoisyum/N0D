from dataclasses import dataclass

@dataclass
class User:
    id: int
    discord_id: int | None
    user_root: int | None

@dataclass
class Entry:
    id: int
    timestamp: float
    source: int | None
    name: str
    desc: str | None
    data: dict[str, str]
    perm: list[tuple[User, str]]
