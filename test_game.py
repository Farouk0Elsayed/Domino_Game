from domino import Domino_Tile, Domino_Deck
from player import Player
from board import Domino_Board
from game_engine import GameEngine


class Test_Game:

    def __init__(self):
        self.passed = 0
        self.failed = 0

    # Print the result of one test
    def check(self, test_name, condition):
        if condition:
            self.passed += 1
            print(f"{test_name}: Passed")
        else:
            self.failed += 1
            print(f"{test_name}: Failed")

    # Create a new game with two human players
    def create_engine(self):
        player1 = Player("Player 1", "human")
        player2 = Player("Player 2", "human")
        engine = GameEngine([player1, player2], 1)
        engine.start_game()
        return engine

    # Remove all tiles from the player's hand
    def clear_hand(self, player):
        for tile in list(player.get_hand()):
            player.remove_tile(tile)

    # Draw all tiles from the Boneyard
    def drain_deck(self, engine):
        while not engine.deck.is_empty():
            engine.deck.draw()

    def test_deck_creation(self):
        deck = Domino_Deck()
        tiles = deck.draw_multiple(28)
        unique_tiles = set()

        for tile in tiles:
            left, right = tile.get_value()
            unique_tiles.add((min(left, right), max(left, right)))

        self.check("test_deck_creation", len(tiles) == 28 and len(unique_tiles) == 28)

    def test_deck_shuffle(self):
        normal_deck = Domino_Deck()
        shuffled_deck = Domino_Deck()
        shuffled_deck.shuffle()

        normal_order = [t.get_value() for t in normal_deck.draw_multiple(28)]
        shuffled_order = [t.get_value() for t in shuffled_deck.draw_multiple(28)]

        same_tiles = sorted(normal_order) == sorted(shuffled_order)
        different_order = normal_order != shuffled_order

        self.check("test_deck_shuffle", same_tiles and different_order)

    def test_distribution(self):
        engine = self.create_engine()
        correct = True

        for player in engine.players:
            if player.get_hand_size() != 7:
                correct = False

        if engine.deck.remaining_count() != 14:
            correct = False

        self.check("test_distribution", correct)

    def test_valid_move(self):
        engine = self.create_engine()
        engine.board.clear()
        engine.board.add_first_tile(Domino_Tile(3, 4))

        right_move = engine.is_valid_move(Domino_Tile(4, 5), "Right")
        left_move = engine.is_valid_move(Domino_Tile(3, 1), "Left")

        self.check("test_valid_move", right_move and left_move)

    def test_invalid_move(self):
        engine = self.create_engine()
        engine.board.clear()
        engine.board.add_first_tile(Domino_Tile(3, 4))

        tile = Domino_Tile(0, 1)
        left_move = engine.is_valid_move(tile, "Left")
        right_move = engine.is_valid_move(tile, "Right")

        self.check("test_invalid_move", not left_move and not right_move)

    def test_left_placement(self):
        board = Domino_Board()
        board.add_first_tile(Domino_Tile(3, 4))
        board.place_left(Domino_Tile(2, 3))

        correct = (board.get_left_end() == 2
                   and board.get_right_end() == 4
                   and board.get_board_size() == 2)

        self.check("test_left_placement", correct)

    def test_right_placement(self):
        board = Domino_Board()
        board.add_first_tile(Domino_Tile(3, 4))
        board.place_right(Domino_Tile(4, 5))

        correct = (board.get_left_end() == 3
                   and board.get_right_end() == 5
                   and board.get_board_size() == 2)

        self.check("test_right_placement", correct)

    def test_draw_tile(self):
        engine = self.create_engine()
        player = engine.players[0]

        hand_before = player.get_hand_size()
        deck_before = engine.deck.remaining_count()

        engine.draw_tile(player)

        correct = (player.get_hand_size() == hand_before + 1
                   and engine.deck.remaining_count() == deck_before - 1)

        self.check("test_draw_tile", correct)

    def test_winner(self):
        engine = self.create_engine()
        player = engine.players[0]

        self.clear_hand(player)

        correct = player.has_empty_hand() and engine.check_winner() == player

        self.check("test_winner", correct)

    def test_blocked_game(self):
        engine = self.create_engine()
        player1 = engine.players[0]
        player2 = engine.players[1]

        self.clear_hand(player1)
        self.clear_hand(player2)
        self.drain_deck(engine)

        engine.board.clear()
        engine.board.add_first_tile(Domino_Tile(0, 0))

        player1.add_tile(Domino_Tile(1, 1))
        player2.add_tile(Domino_Tile(2, 2))

        self.check("test_blocked_game", engine.check_blocked_game())

    def run_all_tests(self):
        self.test_deck_creation()
        self.test_deck_shuffle()
        self.test_distribution()
        self.test_valid_move()
        self.test_invalid_move()
        self.test_left_placement()
        self.test_right_placement()
        self.test_draw_tile()
        self.test_winner()
        self.test_blocked_game()

        print(f"Passed: {self.passed}, Failed: {self.failed}")


test = Test_Game()
test.run_all_tests()
