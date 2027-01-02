from n0d import N0D
from n0dObjects import Entry
from dataclasses import dataclass

@dataclass
class Project:
    entry: Entry
    status: str
    progress: float

    @classmethod
    def fromEntry(cls, entry: Entry):
        return cls(entry = entry, status = entry.data["status"], progress = float(entry.data["progress"]))


class Projects:
    def __init__(self, n0d: N0D):
        self.n0d = n0d

    def addProject(
        self, 
        name: str, 
        desc: str | None = None, 
        parent: int | None = None
    ) -> int: 
        return self.n0d.createEntry(
            source = self.n0d.user.user_root if parent is None else parent,
            name = name,
            desc = desc,
            data = {
                "addon": "projects",
                "status": "new", 
                "progress": "0.0"
            }
        )

    def listProjects(self, id: int) -> list[Entry]: 
        return [e for e in self.n0d.listChildren(id) if e.data.get("addon") == "project"]

