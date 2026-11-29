# Author: Jiazhang Hu
# GitHub username: jhu3373
# Date: 2026/5/29
# Description: A class named AnimalGame for playing an animal-themed abstract board game.
#            It initializes the game board, manages player turns, validates piece movement,
#            and updates the game state.

class AnimalGame:

    def __init__(self):
        """
        An init method that initializes board, turn and game state.
        """
        self._turn = "tangerine"
        self._game_state = "UNFINISHED"
        self._board = {}

        pieces = [Beluga, Axolotl, Wombat, Quokka, Wombat, Axolotl, Beluga]
        columns = ["a", "b", "c", "d", "e", "f", "g"]

        # Initialize every square on the board to be empty.
        for row in range(1,8):
            for col in columns:
                self._board[col + str(row)] = None

        for index in range(7):
            # put tangerine pieces on row 1
            self._board[columns[index] + "1"] = pieces[index]("tangerine")

            # put amethyst pieces on row 7
            self._board[columns[index] + "7"] = pieces[index]("amethyst")

    def get_game_state(self):
        """
        return current game state
        """
        return self._game_state

    def make_move(self, src, des):
        """
        Check if the move is valid by using the board and piece's valid_move method.
        If the move is valid, update the board, capture any enemy piece on the destination
        position and update the game state.
        Return true if the move is valid and completed, false otherwise.
        """
        # if the game has already been won, the move is invalid
        if self._game_state == "TANGERINE_WON" or self._game_state == "AMETHYST_WON":
            print("Invalid move: Game is already won.")
            return False
        # if the square being moved from does not contain a piece, the move is invalid
        if self._board.get(src) is None:
            print("Invalid move: No piece to move.")
            return False
        # if the square being moved from does not contain a piece belonging to the player
        # whose turn it is, the move is invalid
        if self._board.get(src).get_color() != self._turn:
            print("Invalid move: Try to move opponent's piece.")
            return False
        # if the square being moved to contains a friendly piece, the move is invalid
        if self._board.get(des) is not None:
            if self._board.get(des).get_color() == self._turn:
                print("Invalid move: Friendly piece at the target square.")
                return False
        # if the piece can not legally move to the destination position, the move is invalid
        if self._board.get(src).valid_move(src, des) is False:
            return False
        # if the piece's locomotion is sliding, check if the path is blocked. If so, the move is invalid.
        if self._board.get(src).get_locomotion() == "sliding":
            if self.check_block(src, des):
                return False

        # the movement is valid
        # check if a bulga is captured
        captured_piece = self._board.get(des)
        if isinstance(captured_piece, Beluga):
            if self._turn == "tangerine":
                self._game_state = "TANGERINE_WON"
            else:
                self._game_state = "AMETHYST_WON"
        # update the board
        self._board.update({des:self._board.get(src)})
        self._board.update({src:None})

        # update the turn
        self.switch_turn()

        return True

    def check_block(self, src, des):
        """
        Check whether there is any piece between src and des.
        Return true if the path is blocked, false otherwise.
        """
        # covert source position's algebraic notation to number
        src_col = ord(src[0]) - ord("a")
        src_row = int(src[1])

        # covert destination position's algebraic notation to number
        des_col = ord(des[0]) - ord("a")
        des_row = int(des[1])

        # Decide the direction for column
        if des_col > src_col:
            col_step = 1  # moving right
        elif des_col < src_col:
            col_step = -1 # moving left
        else:
            col_step = 0

        # Decide the direction for row
        if des_row > src_row:
            row_step = 1  # moving up
        elif des_row < src_row:
            row_step = -1 # moving down
        else:
            row_step = 0

        # move to next position to be checked
        col = src_col + col_step
        row = src_row + row_step

        while col != des_col or row != des_row:
            # change column to label a-g
            col_name = chr(col + ord("a"))
            row_name = str(row)
            position = col_name + row_name

            # if the position is blocked
            if self._board.get(position) is not None:
                return True

            col += col_step
            row += row_step

        return False

    def switch_turn(self):
        """
        switch the turn to next player
        """
        if self._turn == "tangerine":
            self._turn = "amethyst"
        else:
            self._turn = "tangerine"


class Piece:
    def __init__(self, color):
        """
        An init method that initializes the piece's color，
        """
        self._color=color
        self._distance = None
        self._direction = None
        self._locomotion = None

    def get_color(self):
        return self._color

    def get_locomotion(self):
        return self._locomotion

class Beluga(Piece):
    def __init__(self, color):
        """
        Initialize a Beluga piece with color, locomotion, direction and distance.
        """
        super().__init__(color)
        self._locomotion = "jumping"
        self._direction = "orthogonal"
        self._distance = 2

    def valid_move(self, src, des):
        """
        Determine whether the Beluga can legally move from src to des.
        Return true if the move is valid for a Beluga, false otherwise.
        """
        col_distance, row_distance = abs_distance(src, des)

        # if Beluga moves 2 squares vertically
        if col_distance == 0 and row_distance == self._distance:
            return True
        # if Beluga moves 2 squares horizontally
        if col_distance == self._distance and row_distance == 0:
            return True

        # if Beluga moves 1 square diagonally (alternative move)
        if col_distance == 1 and row_distance == 1:
            return True

        return False

class Axolotl(Piece):
    def __init__(self, color):
        """
        Initialize an Axolotl piece with color, locomotion, direction and distance.
        """
        super().__init__(color)
        self._locomotion="jumping"
        self._direction="diagonal"
        self._distance=1

    def valid_move(self, src, des):
        """
        Determine whether the Axolotl can legally move from src to des.
        Return true if the move is valid for an Axolotl, false otherwise.
        """
        col_distance, row_distance = abs_distance(src, des)
        # if Axolotl moves 1 square diagonally
        if col_distance == self._distance and row_distance == self._distance:
            return True

        # if Axolotl moves 1 square vertically (alternative move)
        if col_distance == 0 and row_distance == 1:
            return True

        # if Axolotl moves 1 square horizontally (alternative move)
        if col_distance == 1 and row_distance == 0:
            return True

        return False

class Wombat(Piece):
    def __init__(self, color):
        """
        Initialize a Wombat piece with color, locomotion, direction and distance.
        """
        super().__init__(color)
        self._locomotion = "sliding"
        self._direction = "diagonal"
        self._distance = 3

    def valid_move(self, src, des):
        """
        Determine whether the Wombat can legally move from src to des.
        Return true if the move is valid for a Wombat, false otherwise.
        """
        col_distance, row_distance = abs_distance(src, des)

        # if Wombat moves between 1 and 3 squares diagonally
        if col_distance == row_distance and 1 <= col_distance <= self._distance:
            return True

        # if Wombat moves 1 square vertically (alternative move)
        if col_distance == 0 and row_distance == 1:
            return True

        # if Wombat moves 1 square horizontally (alternative move)
        if col_distance == 1 and row_distance == 0:
            return True

        return False
    
class Quokka(Piece):
    def __init__(self, color):
        """
        Initialize a Quokka piece with color, locomotion, direction and distance.
        """
        super().__init__(color)
        self._locomotion = "sliding"
        self._direction = "orthogonal"
        self._distance = 4

    def valid_move(self, src, des):
        """
        Determine whether the Quokka can legally move from src to des.
        Return true if the move is valid for a Quokka, false otherwise.
        """
        col_distance, row_distance = abs_distance(src, des)
        # if Quokka moves between 1 and 4 squares horizontally
        if 1 <= col_distance <= self._distance and row_distance == 0:
            return True
        # if Quokka moves between 1 and 4 squares vertically
        if col_distance == 0 and 1 <= row_distance <= self._distance:
            return True

        # if Quokka moves 1 square diagonally (alternative move)
        if col_distance == 1 and row_distance == 1:
            return True

        return False
    
def abs_distance(src, des):
    """
    Calculate and return the absolute column distance and row distance between src and des.
    """
    # covert source position's algebraic notation to number
    src_col = ord(src[0]) - ord("a")
    src_row = int(src[1])

    # covert destination position's algebraic notation to number
    des_col = ord(des[0]) - ord("a")
    des_row = int(des[1])

    col_distance = abs(des_col - src_col)
    row_distance = abs(des_row - src_row)

    return col_distance, row_distance







