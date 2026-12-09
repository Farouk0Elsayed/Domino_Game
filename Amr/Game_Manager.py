

from player import Player
from game_engine import Game_Engine
from agent import Domino_AI
class Game_Manager:

    def __init__(self, game_mode):

        self.game_mode = game_mode
        self.players = []
        self.game_engine = None
        self.current_player_index = 0
        self.ai_agent = Domino_AI()

    def create_players(self):

        if self.game_mode ==2: 

            human_player = Player("Human", "human")
            ai_player = Player("AI", "ai")
            self.players.append(human_player)
            self.players.append(ai_player)
        elif self.game_mode ==1:

            player1 = Player("Player 1", "human")
            player2 = Player("Player 2", "human")
            self.players.append(player1)
            self.players.append(player2)
        


    def initialize_game(self):
        self.create_players()
        self.game_engine=Game_Engine(self.players, self.game_mode)


    def start(self):

      # فاروق يرجع اوبجكت اللاعب اللي بيدأ
       starting_player = self.game_engine.start_game()
       starting_index = self.players.index(starting_player)
       self.current_player_index = 1 - starting_index

    def pass_turn(self):
      current_player = self.get_current_player()

      if self.game_engine.can_draw(current_player):
        self.next_turn()
        return True

      return False
    
    def draw_tile(self):
      current_player = self.get_current_player()

      legal_moves = self.game_engine.get_legal_moves(current_player)

      if legal_moves:
        return None

      drawn_tile = self.game_engine.draw_tile()

      if drawn_tile is None:
        self.pass_turn()

      return drawn_tile
    
    def get_current_player(self):

        return self.players[self.current_player_index]

    def next_turn(self):

        if self.current_player_index ==0:
            self.current_player_index = 1
        else:
            self.current_player_index = 0    


    def is_human_turn(self):
        current_player = self.get_current_player()
        return current_player.player_type == "human"

    def is_ai_turn(self):
        current_player = self.get_current_player()
        return current_player.player_type == "ai"

    def handle_turn(self, tile=None, side=None):

        current_player = self.get_current_player()

        if current_player.player_type == "human":

            if tile is None or side is None:
                return False

        elif current_player.player_type == "ai":

            legal_moves = self.game_engine.get_legal_moves(current_player)

            if not legal_moves:
                return False

            suitable_move = self.ai_agent.get_best_move(
                self.game_engine.get_game_state(),
                legal_moves
            )

            if suitable_move is None:
                return False

            tile, side = suitable_move

        else:
            return False

        move_success = self.game_engine.make_move(
            current_player, tile, side
        )

        if move_success:
            self.next_turn()

        return move_success

    def is_game_over(self):
        return self.game_engine.is_game_over()

    def get_winner(self):
        return self.game_engine.check_winner()