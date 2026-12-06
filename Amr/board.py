

class Domino_Board:

    def __init__(self):

        self.board_tiles = []
        self.left_end = None
        self.right_end = None

    def add_first_tile(self, tile):
        self.board_tiles.append(tile)

        self.left_end = tile.get_left_value()
        self.right_end = tile.get_right_value()


    def place_left(self, tile):
        if tile.get_right_value() == self.left_end:
            self.board_tiles.insert(0, tile)
            self.left_end = tile.get_left_value()
        else:
            tile.flip()
            self.board_tiles.insert(0, tile)
            self.left_end = tile.get_left_value()


    def place_right(self, tile):
        if tile.get_left_value() == self.right_end:
            self.board_tiles.append(tile)
            self.right_end = tile.get_right_value()
        else:
            tile.flip()
            self.board_tiles.append(tile)
            self.right_end = tile.get_right_value()

    def get_left_end(self):

        return self.left_end

    def get_right_end(self):
        return self.right_end

    def get_tiles(self):
        board_tiles_copy = self.board_tiles.copy()
        return board_tiles_copy

    def is_empty(self):
        return len(self.board_tiles) == 0

    def get_board_size(self):
        return len(self.board_tiles)

    def clear(self):
        self.board_tiles = []
        self.left_end = None
        self.right_end = None
