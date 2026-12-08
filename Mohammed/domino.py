import random


class Domino_Tile:
    def __init__(self, Left = None, Right = None):
        self.Right = Right
        self.Left = Left

    def get_value(self):
        return (self.Left, self.Right)

    def get_Right_value(self):
        return self.Right
    
    def get_Left_value(self):
            return self.Left

    def get_points(self):
        return self.Right + self.Left

    def is_double(self):
        return self.Right == self.Left

    def matches(self, number):
        return self.Right == number or self.Left == number

    def get_other_side(self, number):
        if self.Right == number:
            return self.Left
        elif self.Left == number:
            return self.Right
        else:
            return None

    def flip(self):
        self.Right, self.Left = self.Left, self.Right

    def __str__(
        self,
    ):
        return f"({self.Left} | {self.Right})"

    def __eq__(self, other):
        return (self.Left == other.Left and self.Right == other.Right) or (
            self.Left == other.Right and self.Right == other.Left
        )


class Domino_Deck:
    def __init__(self):
        self.Tiles = []
        

    def set_tiles(self, tiles):
        for Left in range(7):
            for Right in range(Left, 7):
                Tile = Domino_Tile(Left, Right)
                tiles.append(Tile)
        
        self.Tiles = tiles

    def shuffle(self, tiles):
        random.shuffle(tiles)
        random.shuffle(tiles)

    def is_empty(self):
        return len(self.Tiles) == 0

    def draw(self):
        if self.is_empty():
            return None
        else:
            return self.Tiles.pop()

    def remaining_count(self):

        return len(self.Tiles)
