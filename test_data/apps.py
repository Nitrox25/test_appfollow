from dataclasses import dataclass


@dataclass(frozen=True)
class WorkspaceApp:
    name: str


INSTAGRAM = WorkspaceApp(name="Instagram")
