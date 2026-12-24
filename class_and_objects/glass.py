class Glass:
    CAPACITY = 250

    def __init__(self, content:int = 0):
        self.content = content


    def fill(self,ml):
        if self.content + ml <= self.CAPACITY:
            self.content += ml
            return f'Glass filled with {ml} ml'
        return f'Cannot add {ml} m'

    def empty(self):
        self.content  = 0

        return f'Glass is now empty'

    def info(self):
        return f'{self.CAPACITY - self.content} ml lef'

glass = Glass()

print(glass.fill(100))

print(glass.fill(200))

print(glass.empty())

print(glass.fill(200))

print(glass.info())

