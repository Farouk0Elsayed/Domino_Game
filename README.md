# Domino AI

A Python-based Domino game project designed to provide a playable
graphical experience with two game modes: **Player vs AI** and **Player
vs Player**. The project is planned as an academic Artificial
Intelligence course project, with a lightweight game-playing agent based
on a **Greedy Algorithm** and **Heuristic Evaluation**.

> **Project status:** Planning and design stage. Implementation has not
> started yet. The architecture, classes, functions, game rules, and AI
> behavior described below are the proposed project specification and
> should be treated as the development target---not as already
> implemented functionality.

------------------------------------------------------------------------

## Table of Contents

-   [1. Project Overview](#1-project-overview)
-   [2. Project Goals](#2-project-goals)
-   [3. Game Modes](#3-game-modes)
-   [4. Game Rules and Gameplay](#4-game-rules-and-gameplay)
-   [5. AI Design](#5-ai-design)
-   [6. Technology Stack](#6-technology-stack)
-   [7. Project Structure](#7-project-structure)
-   [8. Proposed Classes and
    Responsibilities](#8-proposed-classes-and-responsibilities)
-   [9. Main Game Flow](#9-main-game-flow)
-   [10. Installation and Setup](#10-installation-and-setup)
-   [11. Running the Project](#11-running-the-project)
-   [12. Testing Strategy](#12-testing-strategy)
-   [13. Development Guidelines](#13-development-guidelines)
-   [14. Team](#14-team)
-   [15. Planned Development Phases](#15-planned-development-phases)
-   [16. Future Improvements](#16-future-improvements)
-   [17. Project Status](#17-project-status)

------------------------------------------------------------------------

## 1. Project Overview

**Domino AI** is a planned desktop Domino game developed in Python. It
is intended to combine the basic rules of Domino with a simple AI
opponent that can select moves using a Greedy strategy and a heuristic
scoring function.

The project focuses on:

-   Implementing the core mechanics of a standard Double-Six Domino
    game.
-   Providing a graphical user interface (GUI).
-   Supporting human-versus-human and human-versus-AI gameplay.
-   Separating game logic, AI decision-making, and GUI code into
    independent modules.
-   Keeping the AI approach understandable and suitable for an
    introductory AI course project.

The initial scope deliberately avoids advanced game-search techniques
and machine-learning models. The goal is to deliver a functional,
understandable game with a basic decision-making agent.

## 2. Project Goals

The main goals are to:

1.  Build a playable Domino game using Python.
2.  implement the core game rules and validate legal moves.
3.  Provide two game modes: Player vs Player and Player vs AI.
4.  Develop an AI agent that evaluates available moves and selects one
    using a Greedy Algorithm.
5.  Use a heuristic function to estimate the immediate value of
    candidate moves.
6.  Create a clear and accessible graphical interface.
7.  Organize the code using modular design and clear responsibilities.
8.  Test the game rules and AI decisions independently from the GUI.

## 3. Game Modes

The planned game will support the following modes.

### 3.1 Player vs AI

-   One human player competes against the computer-controlled AI.
-   The human player selects and places a legal tile through the GUI.
-   The AI evaluates its legal moves and chooses one according to the
    implemented heuristic.
-   Turns alternate until a player wins or the game becomes blocked.

### 3.2 Player vs Player

-   Two human players play on the same device.
-   Players take turns selecting and placing legal tiles.
-   The game engine validates moves and manages turn progression.

> **Scope decision:** The 2 vs 2 team mode is excluded from the current
> project scope.

## 4. Game Rules and Gameplay

The following rules define the intended initial ruleset. They should be
implemented consistently by the game engine and reflected in the GUI.

### 4.1 Domino Set

The game is planned to use a **Double-Six Domino set**:

-   28 unique tiles.
-   Each tile contains two values, each ranging from 0 to 6.
-   A tile is represented as a pair, such as `(2, 5)` or `(6, 6)`.
-   A double is a tile whose two values are equal, such as `(3, 3)`.

### 4.2 Initial Distribution

For a two-player game:

-   Each player receives 7 tiles.
-   The remaining 14 tiles form the Boneyard (draw pile).
-   The board starts empty.

### 4.3 Starting Player

The intended starting rule is:

-   The player holding the highest double starts.
-   If the starting rule cannot identify a player because neither player
    has a double, a fallback rule must be defined during implementation
    (for example, selecting the highest-value tile).

The exact tie-breaking and fallback behavior should be handled centrally
by the game engine rather than duplicated in the GUI.

### 4.4 Legal Moves

A tile can be placed if at least one of its values matches one of the
two open ends of the board.

For example, if the board's open ends are `2` and `5`, a tile containing
`2` or `5` can be played.

The game engine is responsible for:

-   Identifying the current open ends.
-   Finding all legal tiles in a player's hand.
-   Determining the correct orientation of a placed tile.
-   Rejecting invalid moves without changing the game state.

### 4.5 Drawing and Passing

The intended draw rule is:

1.  If the current player has no legal move, they draw from the
    Boneyard.
2.  They continue drawing until they obtain a playable tile or the
    Boneyard becomes empty.
3.  If no legal move is available and the Boneyard is empty, the player
    passes.
4.  The turn then moves to the other player.

The implementation should prevent drawing when the Boneyard is empty and
should avoid infinite turn loops.

### 4.6 Winning Conditions

A player wins immediately when they successfully play the last tile in
their hand.

### 4.7 Blocked Game

A game is blocked when neither player can make a legal move and the
Boneyard is empty.

In that case, the planned winner is the player with the lower total pip
count in their remaining hand.

If both players have the same pip total, the implementation should apply
a clearly defined tie rule (for example, declare a draw).

### 4.8 Game State

The game engine should maintain the authoritative game state, including:

-   The players and their hands.
-   The board and its open ends.
-   The Boneyard.
-   The current player.
-   The current game mode.
-   The game status (in progress, won, blocked, or drawn).
-   The winner, when one exists.

## 5. AI Design

### 5.1 Approach

The AI is planned to use a **Greedy Algorithm** supported by a
**Heuristic Evaluation Function**.

At each AI turn:

1.  Retrieve all legal moves available to the AI.
2.  Evaluate each candidate move using the heuristic function.
3.  Select the move with the highest score.
4.  Execute the selected move through the game engine.
5.  If no legal move exists, follow the game's draw/pass rules.

The AI should use the same legal-move validation and move-execution
logic as a human player. It must not bypass the game engine.

### 5.2 Greedy Algorithm

A Greedy Algorithm selects the best-looking available action according
to the current evaluation criteria. It makes a local decision at each
turn and does not search all possible future game sequences.

This approach is suitable for the project's intended introductory scope
because it is relatively simple to implement, explain, and test.

### 5.3 Heuristic Evaluation

The heuristic function is planned to assign a numerical score to each
legal move. Candidate factors discussed for the initial design include:

-   **Tile value:** Prefer playing tiles with a high total pip value
    when this helps reduce the points remaining in the AI's hand.
-   **Doubles:** Consider whether playing a double is strategically
    useful.
-   **Remaining hand:** Consider the values and matching opportunities
    left in the AI's hand after the move.
-   **Open ends:** Consider which values will remain available at the
    two ends of the board.
-   **Future playability:** Prefer moves that preserve useful matching
    options for subsequent turns.

These are design considerations, not a finalized scoring formula. The
exact weights, score range, tie-breaking behavior, and any additional
conditions must be decided and documented when the heuristic is
implemented.

### 5.4 AI Limitations

The initial AI is not intended to use:

-   Machine Learning or Neural Networks.
-   Minimax search.
-   Alpha-Beta Pruning.
-   Monte Carlo Tree Search.

The Greedy strategy may fail to anticipate an opponent's longer-term
plan. This is an accepted limitation of the initial project scope.

## 6. Technology Stack

The intended technology choices are:

  -----------------------------------------------------------------------
  Technology                          Planned Purpose
  ----------------------------------- -----------------------------------
  Python 3                            Main programming language

  Pygame                              Graphical interface and game
                                      rendering

  `random`                            Shuffling and random tile
                                      distribution

  `unittest` or `pytest`              Automated testing (final choice to
                                      be confirmed)
  -----------------------------------------------------------------------

**Dependency note:** These are planned technologies. Exact Python and
Pygame versions, the final testing framework, and the dependency file
have not yet been established. A `requirements.txt` file should be added
once the dependencies and versions are selected.

## 7. Project Structure

The proposed folder structure is:

``` text
Domino-AI/
│
├── main.py
│
├── game/
│   ├── __init__.py
│   ├── domino.py
│   ├── player.py
│   ├── board.py
│   ├── game_engine.py
│   └── game_manager.py
│
├── ai/
│   ├── __init__.py
│   ├── agent.py
|   ├── MinMax.py
│   └── heuristic.py
│  
├── gui/
│   ├── __init__.py
│   ├── menu.py
│   ├── game_screen.py
│   └── components.py
│
├── assets/
│   ├── images/
│   └── fonts/
│
├── tests/
│   ├── test_game.py
│   └── test_ai.py
│
└── README.md
```

### Directory Responsibilities

  -----------------------------------------------------------------------
  Path                                Responsibility
  ----------------------------------- -----------------------------------
  `main.py`                           Application entry point;
                                      initializes and starts the
                                      application.

  `game/`                             Core Domino data models, rules,
                                      board state, and game flow.

  `ai/`                               AI move selection and heuristic
                                      evaluation.

  `gui/`                              Menus, game screen, reusable visual
                                      components, and user interaction.

  `assets/images/`                    Image assets used by the interface.

  `assets/fonts/`                     Font files used by the interface.

  `tests/`                            Automated tests for game logic and
                                      AI behavior.

  `README.md`                         Project documentation and
                                      development reference.
  -----------------------------------------------------------------------

## 8. Proposed Classes and Responsibilities

The following class design is a proposed starting point. Names and
interfaces may be adjusted during implementation, but responsibilities
should remain separated.

### 8.1 `game/domino.py`

#### `DominoTile`

Represents one Domino tile.

Proposed responsibilities:

-   Store the two values on the tile.
-   Identify whether the tile is a double.
-   Calculate the tile's pip total.
-   Provide a representation suitable for debugging and display.

Proposed methods:

  Method             Responsibility
  ------------------ ---------------------------------------------------
  `is_double()`      Returns whether both tile values are equal.
  `pip_sum()`        Returns the sum of the tile's two values.
  `matches(value)`   Checks whether either side matches a given value.
  `get_values()`     Returns the tile's two values.

#### `DominoDeck`

Represents the complete set of Domino tiles and manages drawing and
shuffling.

Proposed responsibilities:

-   Generate the 28 unique Double-Six tiles.
-   Shuffle the tiles.
-   Draw a tile when the Boneyard is not empty.
-   Report the number of remaining tiles.

Proposed methods:

  Method                Responsibility
  --------------------- ---------------------------------------------
  `generate_tiles()`    Creates the complete Double-Six set.
  `shuffle()`           Randomizes the tile order.
  `draw_tile()`         Removes and returns one tile, if available.
  `remaining_count()`   Returns the number of tiles remaining.
  `is_empty()`          Checks whether the deck is empty.

### 8.2 `game/player.py`

#### `Player`

Represents a human or AI player.

Proposed attributes:

-   Player name or identifier.
-   Player type (human or AI).
-   Current hand of Domino tiles.

Proposed methods:

  -----------------------------------------------------------------------
  Method                              Responsibility
  ----------------------------------- -----------------------------------
  `add_tile(tile)`                    Adds a tile to the player's hand.

  `remove_tile(tile)`                 Removes a selected tile from the
                                      hand.

  `has_tile(tile)`                    Checks whether the player owns a
                                      tile.

  `get_hand()`                        Returns the player's current hand.

  `hand_size()`                       Returns the number of tiles in the
                                      hand.

  `calculate_pip_total()`             Calculates the total pip count
                                      remaining in the hand.

  `has_empty_hand()`                  Checks whether the player has
                                      played all tiles.
  -----------------------------------------------------------------------

### 8.3 `game/board.py`

#### `DominoBoard`

Represents the line of tiles played on the board.

Proposed responsibilities:

-   Store the placed tiles in order.
-   Track the two open ends.
-   Validate whether a tile can connect to an open end.
-   Place a tile on the left or right side with the correct orientation.

Proposed methods:

  -----------------------------------------------------------------------
  Method                              Responsibility
  ----------------------------------- -----------------------------------
  `get_open_ends()`                   Returns the current left and right
                                      open values.

  `can_place(tile)`                   Checks whether a tile can be placed
                                      on either end.

  `get_valid_sides(tile)`             Returns the sides on which a tile
                                      can legally be placed.

  `place_tile(tile, side)`            Places a tile on the selected side
                                      and updates the open ends.

  `is_empty()`                        Checks whether the board has no
                                      tiles.

  `get_tiles()`                       Returns the tiles currently on the
                                      board.

  `reset()`                           Clears the board for a new game.
  -----------------------------------------------------------------------

### 8.4 `game/game_engine.py`

#### `GameEngine`

Contains the core rules and controls the state of one game.

Proposed responsibilities:

-   Initialize a game.
-   Deal tiles to players.
-   Determine the starting player.
-   Validate and execute moves.
-   Manage drawing and passing.
-   Switch turns.
-   Detect a winner or blocked game.
-   Expose game-state information to other modules.

Proposed methods:

  -----------------------------------------------------------------------
  Method                              Responsibility
  ----------------------------------- -----------------------------------
  `start_game()`                      Initializes the board, deck,
                                      players, and first turn.

  `deal_tiles()`                      Distributes the initial tiles to
                                      the players.

  `determine_starting_player()`       Selects the first player according
                                      to the starting rule.

  `get_current_player()`              Returns the player whose turn it
                                      is.

  `get_legal_moves(player)`           Returns all tiles and placements
                                      currently legal for a player.

  `make_move(player, tile, side)`     Validates and executes a player's
                                      move.

  `draw_until_playable(player)`       Draws until a legal move is
                                      available or the deck is empty.

  `pass_turn(player)`                 Records a pass when no legal move
                                      is possible.

  `switch_turn()`                     Changes the active player.

  `check_winner()`                    Checks whether a player has emptied
                                      their hand.

  `check_blocked_game()`              Checks whether the game is blocked.

  `get_game_state()`                  Provides the current state for the
                                      GUI or other modules.

  `reset_game()`                      Resets the game to its initial
                                      state.
  -----------------------------------------------------------------------

### 8.5 `game/game_manager.py`

#### `GameManager`

Coordinates the application-level game session and selected mode.

Proposed responsibilities:

-   Create a game session.
-   Configure Player vs AI or Player vs Player.
-   Coordinate the game engine and the GUI.
-   Request an AI action when it is the AI's turn.
-   Handle restarting or returning to the menu.

Proposed methods:

  -----------------------------------------------------------------------
  Method                              Responsibility
  ----------------------------------- -----------------------------------
  `start_new_game(mode)`              Creates a new session for the
                                      selected mode.

  `set_game_mode(mode)`               Stores the selected game mode.

  `handle_player_action(action)`      Passes a human action to the game
                                      engine.

  `handle_ai_turn()`                  Requests and applies an AI move
                                      when appropriate.

  `restart_game()`                    Starts a fresh game using the
                                      selected mode.

  `return_to_menu()`                  Ends the current session and
                                      returns to the menu flow.
  -----------------------------------------------------------------------

### 8.6 `ai/agent.py`

#### `DominoAI`

Represents the computer-controlled player.

Proposed responsibilities:

-   Obtain legal moves from the game engine.
-   Evaluate candidate moves.
-   Select the best-scoring move.
-   Return an action for the game manager or engine to execute.

Proposed methods:

  -------------------------------------------------------------------------
  Method                                Responsibility
  ------------------------------------- -----------------------------------
  `choose_move(game_state)`             Selects the best available move.

  `get_legal_moves(game_state)`         Retrieves legal candidate moves
                                        using the game rules.

  `evaluate_moves(moves, game_state)`   Scores candidate moves using the
                                        heuristic.

  `make_decision(game_state)`           Produces the AI's next action,
                                        including a draw/pass decision if
                                        required.
  -------------------------------------------------------------------------

### 8.7 `ai/heuristic.py`

#### `DominoHeuristic`

Evaluates the immediate strategic value of candidate moves.

Proposed responsibilities:

-   Calculate a score for a candidate move.
-   Consider tile value and the remaining hand.
-   Consider doubles and the board's open ends.
-   Provide a consistent score for comparing legal moves.

Proposed methods:

  -----------------------------------------------------------------------
  Method                              Responsibility
  ----------------------------------- -----------------------------------
  `evaluate_move(move, game_state)`   Returns a heuristic score for one
                                      candidate move.

  `evaluate_tile_value(tile)`         Evaluates the pip value of a tile.

  `evaluate_remaining_hand(hand)`     Evaluates the hand after a
                                      candidate move.

  `evaluate_open_ends(board, move)`   Evaluates the open ends resulting
                                      from a move.

  `score_move(move, game_state)`      Combines the selected heuristic
                                      factors into one score.
  -----------------------------------------------------------------------

> The methods above are proposed interfaces. During implementation,
> overlapping methods may be consolidated. The final scoring formula
> must be documented alongside the actual code.

### 8.8 `gui/menu.py`

#### `MainMenu`

Represents the main menu.

Proposed responsibilities:

-   Display the game title.
-   Display the available game modes.
-   Allow the user to select a mode.
-   Provide navigation to the game screen or exit.

Proposed methods:

  -----------------------------------------------------------------------
  Method                              Responsibility
  ----------------------------------- -----------------------------------
  `draw()`                            Renders the main menu.

  `handle_event(event)`               Handles menu interactions.

  `select_game_mode(mode)`            Communicates the selected mode to
                                      the application.
  -----------------------------------------------------------------------

### 8.9 `gui/game_screen.py`

#### `GameScreen`

Represents the main gameplay screen.

Proposed responsibilities:

-   Display the Domino board.
-   Display the current player's hand.
-   Display player and turn information.
-   Allow a human player to select and place a tile.
-   Display game results and relevant messages.

Proposed methods:

  Method                  Responsibility
  ----------------------- -----------------------------------------
  `draw()`                Renders the complete game screen.
  `handle_event(event)`   Processes gameplay input.
  `draw_board()`          Renders the placed tiles and open ends.
  `draw_player_hand()`    Renders the current player's hand.
  `draw_game_status()`    Displays the turn and game status.
  `show_game_result()`    Displays the winner or draw result.

### 8.10 `gui/components.py`

Contains reusable GUI components.

#### `Button`

-   Stores button position, dimensions, label, and visual state.
-   Renders the button.
-   Detects mouse interaction.

Proposed methods: `draw()`, `handle_event(event)`, and
`is_clicked(position)`.

#### `TileRenderer`

-   Renders a Domino tile.
-   Displays the two values and divider.
-   Supports the visual orientation needed by the board.

Proposed methods: `draw()`, `get_rect()`, and
`set_orientation(orientation)`.

#### `TextRenderer`

-   Renders text using the selected fonts and styles.
-   Supports common labels and status messages.

Proposed methods: `draw_text(text, position)` and
`draw_centered(text, area)`.

## 9. Main Game Flow

The planned high-level flow is:

``` text
Application Start
       |
       v
    Main Menu
       |
       v
 Select Game Mode
       |
       v
 Initialize Game
       |
       v
 Deal 7 Tiles to Each Player
       |
       v
 Determine Starting Player
       |
       v
    Player Turn
       |
       v
   Legal Move?
    /      \
  Yes       No
   |         |
   v         v
Play Tile  Draw from Boneyard
   |         |
   |     Playable Tile?
   |       /     \
   |     Yes      No + Empty Boneyard
   |      |              |
   |      v              v
   |   Play Tile        Pass
   |      |              |
   +------+--------------+
          |
          v
   Check End Conditions
       /         \
    Finished    Continue
       |            |
       v            v
 Show Result    Switch Turn
                    |
                    +----> Next Turn
```

This diagram describes the intended control flow. The final
implementation may refine the internal sequence while preserving the
game rules.

## 10. Installation and Setup

The following steps describe the intended setup process. They will
become executable instructions once the project files and dependency
versions are created.

### 10.1 Prerequisites

-   Python 3 installed.
-   `pip` available.
-   A code editor or IDE.
-   Pygame installed in the project's Python environment.

### 10.2 Clone the Repository

After the project is published to a Git repository:

``` bash
git clone <repository-url>
cd Domino-AI
```

Replace `<repository-url>` with the actual repository URL.

### 10.3 Create a Virtual Environment

``` bash
python -m venv .venv
```

Activate it:

**Windows (Command Prompt):**

``` bat
.venv\Scripts\activate
```

**Windows (PowerShell):**

``` powershell
.\.venv\Scripts\Activate.ps1
```

**Linux / macOS:**

``` bash
source .venv/bin/activate
```

### 10.4 Install Dependencies

Once `requirements.txt` has been created, install the dependencies with:

``` bash
pip install -r requirements.txt
```

If the dependency file is not yet available, Pygame can be installed
separately:

``` bash
pip install pygame
```

## 11. Running the Project

The intended application entry point is `main.py`.

After implementation:

``` bash
python main.py
```

The application is expected to open the main menu, from which the user
can select Player vs AI or Player vs Player.

> **Current status:** This command is the planned launch command. It
> cannot run successfully until the application entry point and required
> modules have been implemented.

## 12. Testing Strategy

Testing should focus first on the game rules, then on AI decisions, and
finally on integration with the GUI.

### 12.1 Game Logic Tests

The proposed `tests/test_game.py` should cover:

-   Generation of exactly 28 unique Double-Six tiles.
-   Correct shuffling and drawing behavior.
-   Initial distribution of 7 tiles per player.
-   Correct identification of doubles.
-   Correct detection of legal and illegal moves.
-   Correct placement on the left and right ends.
-   Correct updates to the board's open ends.
-   Correct player hand updates after a move.
-   Drawing until a playable tile is found or the Boneyard is empty.
-   Passing when no legal move is available and the Boneyard is empty.
-   Detecting a win when a player's hand becomes empty.
-   Detecting a blocked game and comparing remaining pip totals.
-   Handling a tied blocked-game result.

### 12.2 AI Tests

The proposed `tests/test_ai.py` should cover:

-   AI selection when one legal move exists.
-   AI selection when multiple legal moves exist.
-   Correct scoring and comparison of candidate moves.
-   AI behavior when no legal move exists.
-   Consistency between AI-selected actions and the game engine's move
    validation.
-   Deterministic tie-breaking where applicable.

### 12.3 GUI and Integration Tests

After the core logic is stable, verify:

-   Menu navigation.
-   Correct display of both game modes.
-   Human tile selection and placement.
-   Turn and status updates.
-   AI turn execution.
-   Restart and return-to-menu behavior.
-   Display of win, blocked-game, and draw results.

## 13. Development Guidelines

To keep the project maintainable, contributors should follow these
guidelines.

### 13.1 Separation of Responsibilities

-   `game/` owns the rules and authoritative game state.
-   `ai/` selects actions but does not directly manipulate internal game
    data.
-   `gui/` displays state and collects user input; it should not
    independently implement game rules.
-   `game_manager.py` coordinates the application flow between the game
    engine, AI, and GUI.

### 13.2 Code Quality

-   Use descriptive class, method, and variable names.
-   Keep methods focused on one responsibility.
-   Avoid duplicating game-rule logic.
-   Validate actions before changing the game state.
-   Handle empty hands, empty decks, and blocked games explicitly.
-   Add docstrings to public classes and methods.
-   Keep GUI rendering separate from game-state updates.

### 13.3 Git Workflow

A suggested workflow is:

1.  Create a separate branch for each feature or task.
2.  Make focused commits with descriptive messages.
3.  Test changes before opening a pull request.
4.  Review changes for compatibility with the agreed module interfaces.
5.  Merge only after relevant tests pass.

Suggested branch names:

``` text
feature/game-engine
feature/domino-board
feature/ai-agent
feature/heuristic
feature/gui-menu
feature/game-screen
```

Suggested commit message examples:

``` text
feat: implement domino tile model
feat: add legal move validation
feat: implement greedy AI move selection
fix: handle empty boneyard
test: add blocked game scenarios
docs: update project documentation
```

### 13.4 Interface Coordination

Before implementing modules in parallel, contributors should agree on:

-   Tile representation and orientation.
-   The structure returned by `get_legal_moves()`.
-   The format of a move/action.
-   The fields exposed by `get_game_state()`.
-   How the GUI communicates a selected action.
-   How the AI returns its chosen action.
-   Which module is responsible for turn switching and end-condition
    checks.

These interfaces should be agreed upon early to reduce integration
conflicts.

## 14. Team

The project team is:

  Member   Name
  -------- -------------------
  1        Amr Khaled
  2        Abdullah Hisham
  3        Abdelrahman Magdy
  4        Mohammed Adel
  5        Mahmoud Ahmed
  6        Farouk Mohammed

**Team Name:** ALPANA ELAFDAL

## 15. Planned Development Phases

The following phase allocation reflects the proposed project plan and
can be adjusted by the team.

  -----------------------------------------------------------------------
  Phase                   Scope                   Proposed Contributors
  ----------------------- ----------------------- -----------------------
  Phase 1                 UI/UX design            Mahmoud Ahmed

  Phase 2                 GUI implementation      Abdelrahman Magdy

  Phase 3                 AI Agent implementation Mohammed Adel, Amr
                                                  Khaled, Farouk Mohammed

  Phase 4                 Heuristic Function      Mohammed Adel, Amr
                          implementation          Khaled, Farouk Mohammed

  Phase 5                 Integration of the UI,  Abdullah Hisham, Farouk
                          game logic, and AI      Mohammed
                          components              
  -----------------------------------------------------------------------

The game logic and module interfaces must be coordinated with the GUI
and AI work so that all components integrate against the same rules and
data structures.

## 16. Future Improvements

The following ideas are outside the initial scope and may be considered
after the basic game is complete:

-   Improve the heuristic using gameplay observations and test
    scenarios.
-   Add difficulty levels by changing heuristic weights or decision
    constraints.
-   Add more detailed game statistics.
-   Improve animations and visual feedback.
-   Add sound effects and background music.
-   Add configurable game rules.
-   Add match history and score tracking.
-   Explore Minimax or other search-based strategies as an advanced AI
    extension.

These are potential enhancements, not commitments for the initial
release.

## 17. Project Status

  Component                     Status
  ----------------------------- -----------------
  Project specification         Planned
  Folder structure              Proposed
  Domino tile and deck models   Not implemented
  Player and board models       Not implemented
  Game engine and rules         Not implemented
  Player vs Player mode         Planned
  Player vs AI mode             Planned
  Greedy AI agent               Planned
  Heuristic evaluation          Planned
  Graphical interface           Planned
  Automated tests               Planned
  Integration                   Not started

------------------------------------------------------------------------

## License

No license has been selected yet. Add a `LICENSE` file and update this
section when the team decides how the project may be used, modified, and
distributed.
