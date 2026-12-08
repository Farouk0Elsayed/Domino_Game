from game_engine import Game_Engine
from heuristic import Domino_Heuristic

class MinMax:
    def __init__(self, heuristic, depth=3):
        self.heuristic = heuristic
        self.depth = depth

        self.Domino_Heuristic = Domino_Heuristic()
        self.game_engine = Game_Engine(players=2, game_mode=2)

    def minimax(self, game_state, depth, alpha, beta, maximizing):

        if depth == 0 or game_state["game_over"]:
            return self.evaluate_state(game_state)

        if maximizing:
            best_score = float("-inf")

            for move in self.game_engine.get_legal_moves("current_player"):
                next_game_state = self.simulate_move(game_state, move)

                score = self.minimax(next_game_state, depth - 1, alpha, beta, False)

                best_score = max(best_score, score)

                alpha = max(alpha, best_score)

                if beta <= alpha:
                    break

            return best_score

        else:
            best_score = float("inf")

            for move in self.game_engine.get_legal_moves("current_player"):
                next_game_state = self.simulate_move(game_state, move)

                score = self.minimax(next_game_state, depth - 1, alpha, beta, True)

                best_score = min(best_score, score)

                beta = min(beta, best_score)

                if beta <= alpha:
                    break

            return best_score

    def alpha_beta_pruning(self, game_state, depth, alpha=float("-inf"), beta=float("inf")):

        if game_state["game_over"]:
            if game_state["winner"] == "player_2":
                return 10000

            elif game_state["winner"] == "player_1":
                return -10000

            return 0

        if depth == 0:
            return self.evaluate_state(game_state)

        current_player = game_state["current_player"]
        legal_moves = self.game_engine.get_legal_moves("current_player")

        if current_player == "AI":
            best_score = float("-inf")

            for move in legal_moves:
                next_state = self.simulate_move(game_state, move)
                score = self.alpha_beta_pruning(next_state, depth - 1, alpha, beta)
                best_score = max(best_score, score)
                alpha = max(alpha, best_score)

                if beta <= alpha:
                    break

            return best_score

        else:
            best_score = float("inf")

            for move in legal_moves:
                next_state = self.simulate_move(game_state, move)
                score = self.alpha_beta_pruning(next_state, depth - 1, alpha, beta)
                best_score = min(best_score, score)
                beta = min(beta, best_score)

                if beta <= alpha:
                    break

            return best_score

    def get_best_move(self, game_state):
        best_move = (-1, -1)
        best_score = float("-inf")

        legal_moves = self.game_engine.get_legal_moves("player_2")

        for move in legal_moves:
            next_game_state = self.simulate_move(game_state, move)

            score = self.minimax(
                next_game_state, self.depth - 1, float("-inf"), float("inf"), False
            )

            if score > best_score:
                best_score = score
                best_move = move

        return best_move

    def evaluate_state(self, game_state):
        all_state_AI = self.game_engine.get_ai_game_state()

        ai_hand = all_state_AI["ai_hand"]
        ai_hand_size = len(ai_hand)

        player_1_size = len(game_state["player_1_hand"])

        if game_state.get("game_over", False):
            winner = game_state.get("winner")

            if winner == "player_2":
                return 10000

            elif winner == "player_1":
                return -10000

            return 0

        ai_points = 0
        for u, v in ai_hand:
            ai_points += u + v

        left_end = game_state["left_end"]
        right_end = game_state["right_end"]

        ai_left_moves, ai_right_moves = (
            self.Domino_Heuristic.calculate_move_availability(
                ai_hand, left_end, right_end
            )
        )

        ai_mobility = max(ai_left_moves, ai_right_moves)

        score = 0
        score += (player_1_size - ai_hand_size) * 5
        score -= ai_points * 2
        score += ai_mobility * 3

        return score

    def simulate_move(self, game_state, move):
        tile, side = move

        new_state = game_state.copy()

        new_state["board"] = game_state["board"].copy()
        new_state["player_1_hand"] = game_state["player_1_hand"].copy()
        new_state["player_2_hand"] = game_state["player_2_hand"].copy()

        current_player = game_state["current_player"]

        if current_player == "player_1":
            hand = new_state["player_1_hand"]
            next_player = "player_2"
        else:
            hand = new_state["player_2_hand"]
            next_player = "player_1"

        u, v = tile
        left_end = game_state["left_end"]
        right_end = game_state["right_end"]

        if side == "Left":
            if u == left_end:
                new_state["left_end"] = v
                new_state["board"].insert(0, (v, u))
            else:
                new_state["left_end"] = u
                new_state["board"].insert(0, (u, v))

        elif side == "Right":
            if u == right_end:
                new_state["right_end"] = v
                new_state["board"].append((u, v))
            else:
                new_state["right_end"] = u
                new_state["board"].append((v, u))

        hand.remove(tile)

        new_state["current_player"] = next_player

        if len(hand) == 0:
            new_state["game_over"] = True
            new_state["winner"] = current_player

        return new_state
    
    
