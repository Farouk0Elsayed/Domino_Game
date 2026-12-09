from game_engine import Game_Engine
from heuristic import Domino_Heuristic
from MinMax import MinMax 

DIFFICULTY_LEVELS = {
    "medium": {"label": "Medium", "algo": "greedy"},
    "hard":   {"label": "Hard",   "algo": "MinMax", "depth": 3, "samples": 3,  "time": 1.0}
}

class Domino_AI():

    def __init__(self,heuristic, difficulty):
        self.difficulty = difficulty
        self.config = DIFFICULTY_LEVELS[difficulty]
        self.heuristic = Domino_Heuristic()
        self.MinMax = MinMax(self.heuristic,depth = self.config.get("depth",3) )
        self.game_engine = Game_Engine()

    def has_available_moves(self,legal_moves) :
        return len(legal_moves) > 0
    
    def make_decision(self, game_engine, player):
        legal_moves = game_engine.get_legal_moves(player)
        if not self.has_available_moves(legal_moves):
            return None
        else:
            game_state = game_engine.get_ai_game_state().copy()
            return self.choose_move(game_state, legal_moves)
        
    def choose_move(self,game_state, legal_moves):
        if len(legal_moves)==1:
            return legal_moves[0]
        
        if self.difficulty == "medium":
            tile, side, score = self.heuristic.greedy_Best_First_Search(game_state, legal_moves)           
            return tile, side
        
        elif self.difficulty == "hard":
            return self.MinMax.get_best_move(game_state)
        
    




        
    