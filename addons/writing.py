from n0d import N0D
from n0dObjects import User, Entry

class Writing:
    def __init__(self, n0d: N0D):
        self.n0d = n0d
        self.project_root = self.findRoot()
        if self.project_root is None:
            self.project_root = self.makeRoot()

    def findRoot(self) -> int | None:
        if self.n0d.user.user_root is None:
            raise RuntimeError("No user root")
        for e in self.n0d.listChildren(self.n0d.user.user_root):
            if e.data.get("type") == "root" and e.data.get("addon") == "writing":
                return e.id
        return None

    def makeRoot(self) -> int:  
        return self.n0d.createEntry(
            source=self.n0d.user.user_root,
            name="Root",
            desc=None,
            data={"addon": "writing", "type": "root"}
        )

    def addProject(self, name: str, desc: str | None = None) -> int: 
        return self.n0d.createEntry(
            source=self.project_root,
            name=name,
            desc=desc,
            data={
                "addon": "writing", 
                "type": "project", 
            }
        )

    def listProjects(self, user: User) -> list[Entry]: 
        pass