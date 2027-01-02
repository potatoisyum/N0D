from n0d import N0D
from n0dObjects import User, Entry

class Projects:
    def __init__(self, n0d: N0D):
        self.n0d = n0d
        self.projects_root = self.findRoot()
        if self.projects_root is None:
            self.projects_root = self.makeRoot()

    def findRoot(self) -> int | None:
        if self.n0d.user.user_root is None:
            raise RuntimeError("No user root")
        for e in self.n0d.listChildren(self.n0d.user.user_root):
            if e.data.get("type") == "root" and e.data.get("addon") == "projects":
                return e.id
        return None

    def makeRoot(self) -> int:  
        return self.n0d.createEntry(
            source=self.n0d.user.user_root,
            name="Root",
            desc=None,
            data={
                "addon": "projects", 
                "type": "root"
            }
        )

    def addProject(self, name: str, desc: str | None = None) -> int: 
        return self.n0d.createEntry(
            source=self.projects_root,
            name=name,
            desc=desc,
            data={
                "addon": "projects",
                "type": "project", 
            }
        )

    def listProjects(self, user: User) -> list[Entry]: 
        pass