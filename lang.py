class Lang:
    def __init__(self, f: str, ori: str, trans=""):
        self.f = f
        self.ori = ori
        self.trans = trans

    def __str__(self) -> str:
        return f"{self.ori} -> {self.trans}"
