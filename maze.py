import sys
class Maze():
    def __init__(self, fn):
        with open(fn) as f:
            contents = f.read()
        print(contents)

        contents = contents.splitlines()
        # get height and width
        self.height = len(contents)
        self.width = len(contents[0])

        # get the walls 
        self.walls = []
        for i in range(self.height):
            row = []
            for j in range(self.width):
                if contents[i][j] == 'A':
                    self.start=(i, j)
                    row.append(False)
                elif contents[i][j] == 'B':
                    self.end=(i, j)
                    row.append(False)
                elif contents[i][j] == ' ':
                    row.append(False)
                else:
                    row.append(True)
            self.walls.append(row)
        self.solution = None

    def print(self):
        solution = self.solution[1] if self.solution is not None else None
        print()
        for i, row in enumerate(self.walls):
            for j, col in enumerate(row):
                if col:
                    print("█", end="")
                elif (i, j) == self.start:
                    print('A', end="")
                elif (i, j) == self.end:
                    print('B', end="")
                else:
                    print(' ', end="")
            print()
        print()

m = Maze(sys.argv[1])
m.print()
