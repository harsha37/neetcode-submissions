class MinStack:

    def __init__(self):
        self.stack = []
        self.minn = []

    def push(self, val: int) -> None:
        if not self.minn:
            self.minn.append(val)
        elif val < self.minn[-1]:
            self.minn.append(val)
        else:
            self.minn.append(self.minn[-1])
        self.stack.append(val)

    def pop(self) -> None:
        self.minn.pop()
        return self.stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minn[-1]
