from math import floor

from board import Domino_Board
from player import Player

# Types of Heuristic Search Techniques algorithms will used

# 1/ Greedy Best First Search
#     =>> Generate all legal moves.
#     =>> Evaluate each move using a heuristic.
#     =>> Select the move with the highest score.

# 2/ MinMax + (Alpha & Beta) =>> Find best action
#     =>> Anticipate the opponent's reaction.
#     =>> Evaluate multiple levels of moves.
#     =>> Reduce the number of explored states using Alpha-Beta pruning.
#     =>> Do not assume knowledge of the opponent's hand.


class Domino_Heuristic:
    def __init__(self, Ai_player=Player):

        self.player = (
            Ai_player(name="AI", player_type="AI")
            if isinstance(Ai_player, type)
            else Ai_player
        )

        self.board = Domino_Board()

        self.tiles_in_hand = self.player.get_hand()
        self.tile_in_board = self.board.board_tiles

        # Total remaining tiles for each number
        self.total_remaining_in_each_door = {}

        self.total_in_each_door = 7

        for i in range(7):
            known_tiles = 0

            for u, v in self.tile_in_board:
                if u == i or v == i:
                    known_tiles += 1

            for u, v in self.tiles_in_hand:
                if u == i or v == i:
                    known_tiles += 1

            self.total_remaining_in_each_door[i] = self.total_in_each_door - known_tiles

    # function  to determine the side after play a turn
    def evaluate_open_ends(self, game_state, move=((-1, -1), "", -1)):
        tile, side = move

        left_end_value = game_state["left_end"]
        right_end_value = game_state["right_end"]

        u, v = tile

        if side == "Left":
            left_end_value = v if u == left_end_value else u

        elif side == "Right":
            right_end_value = v if u == right_end_value else u

        return left_end_value, right_end_value

    def calculate_move_availability(self, hand, left_end, right_end):
        left_moves = 0
        right_moves = 0

        for u, v in hand:
            if u == left_end or v == left_end:
                left_moves += 1

            if u == right_end or v == right_end:
                right_moves += 1

        return left_moves, right_moves

    def evaluate_move(self, game_state, move):
        tile, side = move

        left_end, right_end = self.evaluate_open_ends(game_state, move)

        remaining_hand = game_state["player_2_hand"].copy()
        remaining_hand.remove(tile)

        score = self.evaluate_remaining_hand_in_next_turn(
            remaining_hand, left_end, right_end
        )

        score += self.evaluate_double(tile)
        return score

    def evaluate_double(self, tile):
        u, v = tile
        if u == v:
            return 4

        return 0

    def evaluate_remaining_hand_in_next_turn(self, hand, left_end, right_end):

        valid_tiles_for_left = []
        valid_tiles_for_right = []
        left_end_value = left_end
        right_end_value = right_end

        for u, v in hand:
            if u == left_end_value or v == left_end_value:
                valid_tiles_for_left.append((u, v))

            if u == right_end_value or v == right_end_value:
                valid_tiles_for_right.append((u, v))

        edges_for_left_side = []
        edges_for_right_side = []

        for u, v in valid_tiles_for_left:
            if u == left_end_value:
                edges_for_left_side.append((u, v))
            elif v == left_end_value:
                edges_for_left_side.append((v, u))

        for u, v in valid_tiles_for_right:
            if u == right_end_value:
                edges_for_right_side.append((u, v))
            elif v == right_end_value:
                edges_for_right_side.append((v, u))

        probability = floor(
            0.5 * max(len(edges_for_left_side), len(edges_for_right_side))
        )

        return probability

    def get_best_tile(self, total_list_probabilities):

        tile = (-1, -1)
        side = ""
        max_probability = -1

        for cur_tile, cur_side, cur_probability in total_list_probabilities:
            if cur_probability > max_probability:
                tile, side, max_probability = cur_tile, cur_side, cur_probability

        return tile, side, max_probability

    def greedy_Best_First_Search(self, game_state, legal_moves):
        total_list_probabilities = []

        for tile, side in legal_moves:
            probability = self.evaluate_move(game_state, (tile, side))
            
            total_list_probabilities.append((tile , side , probability))
        
        return self.get_best_tile(total_list_probabilities)
    