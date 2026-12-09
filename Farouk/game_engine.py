from board import Domino_Board
from domino import Domino_Deck  # , Domino_Tile
from game_manager import Game_Manager

# add_first_tile(tile)            Place the first tile on the board.
# place_left(tile)                Place a tile on the left side.
# place_right(tile)               Place a tile on the right side.
# get_left_end()                  Return the currently open left value.
# get_right_end()                 Return the currently open right value.
# get_tiles()                     Return all tiles placed on the board.
# is_empty()                      Check whether the board is empty.
# get_board_size()                Return the number of placed tiles.
# clear()                         Reset the board.


# __init__(name, player_type)     Initialize a player.
# add_tile(tile)                  Add a Domino tile to the player's hand.
# remove_tile(tile)               Remove a tile from the player's hand.
# has_tile(tile)                  Check whether the player owns a specific tile.
# get_hand()                      Return the player's current hand.
# get_hand_size()                 Return the number of remaining tiles.
# get_total_points()              Calculate the total points in the player's hand.
# has_empty_hand()                Check whether the player has played all tiles.
# get_matching_tiles(number)      Return all tiles matching a given number.


# __init__(game_mode)             Initialize the game manager.
# create_players()                Create the players according to the selected mode.
# initialize_game()               Prepare all game components.
# start()                         Start the game.
# get_current_player()            Return the current player.
# next_turn()                     Switch to the next player.
# is_human_turn()                 Check whether it is the human player's turn.
# is_ai_turn()                    Check whether it is the AI's turn.
# handle_turn()                   Handle the current player's turn.
# is_game_over()                  Check whether the game has ended.
# get_winner()                    Return the winning player.


class Game_Engine:
    def __init__(self, players, game_mode, Total_score_of_game=0):

        self.game_mode = game_mode  # 1 if P1 VS P2 else 2 if P1 VS AI

        self.Total_score_of_game = Total_score_of_game

        # Player Objects
        if self.game_mode == 1:
            self.player_1 = players[0]
            self.player_2 = players[1]

        else:
            self.player_1 = players[0]
            self.player_2 = players[1]

        # Player one objects
        self._score_player_1 = 0
        self._Turn_Player_1 = False
        self._tiles_player_1: list[tuple[int, int]] = []

        # Player two objects
        self._score_player_2 = 0
        self._Turn_Player_2 = False
        self._tiles_player_2: list[tuple[int, int]] = []

        # Game Objects
        self.board = Domino_Board()
        self.deck = Domino_Deck()
        # self.tile = Domino_Tile()
        self.game_manger = Game_Manager(self.game_mode)

        # All Tiles
        self.__tiles: list[tuple[int, int]] = []
        self.__tiles_used: list[tuple[int, int]] = []
        self.__tiles_not_used: list[tuple[int, int]] = []

    def start_game(self):
        if self.board.is_empty():
            starting_player = None
            self.__tiles.clear()
            self.__tiles_used.clear()
            self.__tiles_not_used.clear()
            self._tiles_player_1.clear()
            self._tiles_player_2.clear()

            self._score_player_1 = 0
            self._score_player_2 = 0

            self.deck.set_tiles(self.__tiles)

            self.deck.shuffle(self.__tiles)

            self._tiles_player_1 = self.player_1.hand = self.__tiles[:7]
            self._tiles_player_2 = self.player_2.hand = self.__tiles[7:14]

            while not self.check_initial_distribution():
                self.deck.shuffle(self.__tiles)
                self._tiles_player_1 = self.player_1.hand = self.__tiles[:7]
                self._tiles_player_2 = self.player_2.hand = self.__tiles[7:14]

            for tile in self._tiles_player_1:
                self.__tiles_used.append(tile)

            for tile in self._tiles_player_2:
                self.__tiles_used.append(tile)

            for tile in self.__tiles:
                if tile not in self.__tiles_used:
                    self.__tiles_not_used.append(tile)

            max_tile_player_1 = (-1, -1)
            for u, v in self._tiles_player_1:
                if u == v and u > max_tile_player_1[0]:
                    max_tile_player_1 = (u, v)

            max_tile_player_2 = (-1, -1)
            for u, v in self._tiles_player_2:
                if u == v and u > max_tile_player_2[0]:
                    max_tile_player_2 = (u, v)

            if max_tile_player_1[0] > max_tile_player_2[0]:
                starting_player = self.player_1
                self._Turn_Player_1 = True
                self.board.add_first_tile(max_tile_player_1)
                self._Turn_Player_1 = False

            elif max_tile_player_1[0] < max_tile_player_2[0]:
                starting_player = self.player_2
                self._Turn_Player_2 = True
                self.board.add_first_tile(max_tile_player_2)
                self._Turn_Player_2 = False

            else:
                max_sum_tile_1 = max_sum_tile_2 = 0

                for u, v in self._tiles_player_1:
                    if max_sum_tile_1 > u + v:
                        max_sum_tile_1 = max(max_sum_tile_1, u + v)
                        max_tile_player_1 = (u, v)

                for u, v in self._tiles_player_2:
                    if max_sum_tile_2 > u + v:
                        max_sum_tile_2 = max(max_sum_tile_2, u + v)
                        max_tile_player_2 = (u, v)

                self._Turn_Player_1 = max_sum_tile_1 > max_sum_tile_2
                self._Turn_Player_2 = max_sum_tile_1 < max_sum_tile_2

                if self._Turn_Player_1:
                    self._Turn_Player_1 = False
                    starting_player = self.player_1
                    self.make_move(self.player_1, max_tile_player_1, "Center")

                else:
                    self._Turn_Player_2 = False
                    starting_player = self.player_2
                    self.make_move(self.player_2, max_tile_player_2, "Center")

            return starting_player         
        else:
            print("The Game is Already Started", end="\n")

    def check_initial_distribution(self):
        for player in [self.player_1, self.player_2]:
            suit_count = [0] * 7

            for tile in player.get_hand():
                left, right = tile

                suit_count[left] += 1

                if left != right:
                    suit_count[right] += 1

            if max(suit_count) > 5:
                return False

        return True

    def get_legal_moves(self, player):
        list_of_legal_moves = []
        left_value, right_value = self.board.get_left_end(), self.board.get_right_end()

        if player is self.player_1:
            for u, v in self._tiles_player_1:
                if u in (left_value, right_value) or v in (left_value, right_value):
                    list_of_legal_moves.append((u, v))

        elif player is self.player_2:
            for u, v in self._tiles_player_2:
                if u in (left_value, right_value) or v in (left_value, right_value):
                    list_of_legal_moves.append((u, v))

        return list_of_legal_moves

    def is_valid_move(self, tile, side):
        if side == "Left":
            left_value = self.board.get_left_end()
            u = tile[0]
            return u == left_value

        if side == "Right":
            right_value = self.board.get_right_end()
            v = tile[1]
            return right_value == v

    def make_move(self, player, tile, side):
        if player is self.player_1:
            if not self.player_1.has_tile(tile):
                return False

            if not self.is_valid_move(tile, side):
                return False

            if side == "Center":
                if not self.board.is_empty():
                    return False

                self.board.add_first_tile(tile)

            elif side == "Left":
                self.board.place_left(tile)

            elif side == "Right":
                self.board.place_right(tile)

            else:
                return False

            if player is self.player_1:
                self._Turn_Player_1 = False
                self.player_1.remove_tile(tile)

            else:
                self._Turn_Player_2 = False
                self.player_2.remove_tile(tile)

            return True

        elif player is self.player_2:
            if not self.player_2.has_tile(tile):
                return False

            if not self.is_valid_move(tile, side):
                return False

            if side == "Center":
                if not self.board.is_empty():
                    return False

                self.board.add_first_tile(tile)

            elif side == "Left":
                self.board.place_left(tile)

            elif side == "Right":
                self.board.place_right(tile)

            else:
                return False

            if player is self.player_2:
                self._Turn_Player_2 = False
                self.player_2.remove_tile(tile)

            else:
                self._Turn_Player_1 = False
                self.player_1.remove_tile(tile)

            return True

    def draw_tile(self):
        if len(self.__tiles_not_used) > 0:
            left_value = self.board.get_left_end()
            right_value = self.board.get_right_end()

            if self._Turn_Player_1:
                for u, v in self.__tiles_not_used:
                    self._tiles_player_1.append((u, v))
                    self.__tiles_used.append((u, v))
                    self.__tiles_not_used.remove((u, v))
                    if u in (left_value, right_value) or v in (left_value, right_value):
                        return (u, v)

            elif self._Turn_Player_2:
                for u, v in self.__tiles_not_used:
                    self._tiles_player_2.append((u, v))
                    self.__tiles_used.append((u, v))
                    self.__tiles_not_used.remove((u, v))
                    if u in (left_value, right_value) or v in (left_value, right_value):
                        return (u, v)

        else:
            print(f"the board not have Tiles it's {len(self.__tiles_not_used)}")

    def can_draw(self, player):
        if len(self.__tiles_not_used) == 0:
            flag = len(self.get_legal_moves(player)) == 0
            if flag:
                print(f"{player} don't have valid tiles to play", end="\n")

            return flag
        else:
            print(f"tiles not used is {len(self.__tiles_not_used)}", end="\n")
            return False

    def pass_turn(self, player):
        return (
            False
            if len(self.get_legal_moves(player)) == 0
            else False
            if self.can_draw
            else self.game_manger.next_turn
        )

    def check_winner(self):
        # Normal Win
        if self.player_1.has_empty_hand():
            self._score_player_1 += self.player_2.get_total_points()
            self.check_blocked_game()

        if self.player_2.has_empty_hand():
            self._score_player_2 += self.player_1.get_total_points()
            self.check_blocked_game()

        # Blocked Game
        if self.check_blocked_game():
            player_1_points = self.player_1.get_total_points()
            player_2_points = self.player_2.get_total_points()

            if player_1_points < player_2_points:
                return self.player_1

            elif player_2_points < player_1_points:
                return self.player_2

            return None

        return None

    def check_blocked_game(self):

        flag_player_1 = self.can_draw(self.player_1)
        sum_player_1 = self.player_1.get_total_points()
        flag_no_tiles_player_1 = self.player_1.has_empty_hand()

        flag_player_2 = self.can_draw(self.player_2)
        sum_player_2 = self.player_2.get_total_points()
        flag_no_tiles_player_2 = self.player_2.has_empty_hand()

        if flag_no_tiles_player_1:
            self._score_player_1 += sum_player_2

        elif flag_no_tiles_player_2:
            self._score_player_2 += sum_player_1

        if flag_player_1 and flag_player_2:
            if sum_player_1 < sum_player_2:
                self._score_player_1 += sum_player_2
                if self._score_player_1 == self.Total_score_of_game:
                    return 1

            elif sum_player_1 > sum_player_2:
                self._score_player_2 += sum_player_1
                if self._score_player_2 == self.Total_score_of_game:
                    return 2
            else:
                print("Both Scores Is Equal", end="\n")

            return True

        else:
            return False

    # for player vs Player
    def get_game_state(self):
        return {
            "board": self.board.get_tiles(),
            "left_end": self.board.get_left_end(),
            "right_end": self.board.get_right_end(),
            "player_1_hand": self._tiles_player_1,
            "player_2_hand": self._tiles_player_2,
            "current_player": self.game_manger.get_current_player(),
            "game_over": self.check_winner() is not None,
            "winner": self.check_winner(),
        }

    # for player VS AI
    def get_ai_game_state(self):
        return {
            "board": self.board.get_tiles(),
            "left_end": self.board.get_left_end(),
            "right_end": self.board.get_right_end(),
            "ai_hand": self.player_2.get_hand(),
            "opponent_hand_size": self.player_1.get_hand_size(),
            "legal_moves": self.get_legal_moves(self.player_2),
            "current_player": self.game_manger.get_current_player(),
        }

    def get_valid_sides(self, tile=(0, 0)):
        left_value = self.board.get_left_end()
        right_value = self.board.get_right_end()
        u, v = tile
        return (
            "Left"
            if u == left_value or v == left_value
            else "Right"
            if u == right_value or v == right_value
            else ""
        )
    def is_game_over(self):
      return (
        self._score_player_1 >= 120
        or self._score_player_2 >= 120
       )    

    def __del__(self):
        pass
