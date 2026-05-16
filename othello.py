# Date: 1/11/25
import random

class RandomBot:
   def __init__(self):
      self.white = "O"
      self.black = "@"
      self.directions = [[-1, -1], [-1, 0], [-1, 1], [0, -1], [0, 1], [1, -1], [1, 0], [1, 1]]
      self.opposite_color = {self.black: self.white, self.white: self.black}
      self.x_max = 8
      self.y_max = 8

   def best_strategy(self, board, color):
      # returns best move
      moves = self.find_moves(board, color)
      if not moves:
         return [-1, -1], 0
      move = random.randint(0, len(moves)-1)
      best = list(moves)[move] 
      return [best//8, best%8], 0

   def stones_left(self, board):
    # returns number of stones that can still be placed (empty spots)
      return sum(row.count(".") for row in board)

   def find_moves(self, board, color):
    moves_found = {}
    for i in range(len(board)):
        for j in range(len(board[i])):
            flipped_stones = self.find_flipped(board, i, j, color)
            if len(flipped_stones) > 0:
                moves_found.update({i*8+j: flipped_stones})
    return moves_found

   def find_flipped(self, board, x, y, c):
    if board[x][y] != ".":
      return []
    color = "O"
    if c == "#000000":
      color = "@"
    flipped_stones = []
    for incr in [[-1, -1], [-1, 0], [-1, 1], [0, -1], [0, 1], [1, -1], [1, 0], [1, 1]]:
        temp_flip = []
        x_pos = x + incr[0]
        y_pos = y + incr[1]
        while 0 <= x_pos < 8 and 0 <= y_pos < 8:
            if board[x_pos][y_pos] == ".":
                break
            if board[x_pos][y_pos] == color:
                flipped_stones += temp_flip
                break
            temp_flip.append([x_pos, y_pos])
            x_pos += incr[0]
            y_pos += incr[1]
    return flipped_stones

class Alpha_beta_AI_bot:
   def __init__(self):
      self.white = "O"
      self.black = "@"
      self.directions = [[-1, -1], [-1, 0], [-1, 1], [0, -1], [0, 1], [1, -1], [1, 0], [1, 1]]
      self.opposite_color = {self.black: self.white, self.white: self.black}
      self.x_max = 8
      self.x_max = 8
      self.positions = [
         [1000, -30, 2, 2, 2, 2, -30, 1000],
         [-30, -40, -1, -1, -1, -1, -40, -30],
         [2, -1, 1, 0, 0, 1, -1, 2],
         [2, -1, 0, 1, 1, 0, -1, 2],
         [2, -1, 0, 1, 1, 0, -1, 2],
         [2, -1, 1, 0, 0, 1, -1, 2],
         [-30, -40, -1, -1, -1, -1, -40, -30],
         [1000, -30, 2, 2, 2, 2, -30, 1000]]

   def best_strategy(self, board, color):
      moves = self.find_moves(board, color)
      if not moves:
         return [-1, -1], 0
      stones = self.stones_left(board)
      if stones > 20:
         depth = 6
      elif 10<stones<= 20:
         depth = 8
      else:
         depth = 10
      best_move = self.alphabeta(board, color, depth)
      if best_move is None:
         return [-1, -1], 0
      return [best_move//8, best_move%8], 0

   def alphabeta(self, board, color, search_depth):
      c = "O"
      if color == "#000000":
         c = "@"
      best_val = -float('inf')
      best_move = None
      alpha = -float('inf')
      beta = float('inf')
      moves = sorted(self.find_moves(board, color).items(),key=lambda x: self.evaluate(self.make_move(board, color, x[0], x[1]), color),reverse=True)
      for move,flipped in moves:
         new_board = self.make_move(board, color, move, flipped)
         val = self.min_value(new_board, self.opposite_color[c], search_depth-1, alpha, beta)
         if val > best_val:
            best_val = val
            best_move = move
         alpha = max(alpha, best_val)
      return best_move

   def max_value(self, board, color, depth, alpha, beta):
      c = "O"
      if color == "#000000":
         c = "@"
      moves = self.find_moves(board, color)
      if depth == 1 or not moves:
         return self.evaluate(board, color)
      val = -float('inf')
      for move,flipped in moves.items():
         new_board = self.make_move(board, color, move, flipped)
         val = max(val, self.min_value(new_board, self.opposite_color[c], depth-1, alpha, beta))
         if val>=beta:
            break #return val
         alpha = max(alpha, val)
      return val

   def min_value(self, board, color, depth, alpha, beta):
      c = "O"
      if color == "#000000":
         c = "@"
      moves = self.find_moves(board, color)
      if depth == 1 or not moves:
         return self.evaluate(board, color)
      val = float('inf')
      for move,flipped in self.find_moves(board, color).items():
         new_board = self.make_move(board, color, move, flipped)
         val = min(val, self.max_value(new_board, self.opposite_color[c], depth-1, alpha, beta))
         if val <= alpha:
            break #return val
         beta = min(beta, val)
      return val

   def stones_left(self, board):
      return sum(row.count(".") for row in board)

   def make_move(self, board, color, move, flipped):
      c = "O"
      if color == self.black:
         c = "@"
      new_board = [row[:] for row in board]
      x, y = move // 8, move%8
      new_board[x][y] = c
      for nx, ny in flipped:
         new_board[nx][ny] = c
      return new_board
   
   def evaluate(self, board, color):
      c = "O"
      if color == "#000000":
         c = "@"
      corners = [(0, 0), (0, 8 - 1), (8 - 1, 0), (8 - 1, 8 - 1)]
      my_corners = sum(1 for x, y in corners if board[x][y] == c)
      opp_corners = sum(1 for x, y in corners if board[x][y] == self.opposite_color[c])
      mobility = len(self.find_moves(board, color)) - len(self.find_moves(board, self.opposite_color[c]))
      score = 0
      for i in range(8):
         for j in range(8):
               if board[i][j] == c:
                  score += self.positions[i][j]
               elif board[i][j] == self.opposite_color[c]:
                  score -= self.positions[i][j]
      return score + (my_corners - opp_corners)*50 + mobility*10
      
      # adjacents = [(0, 1), (1, 0), (1, 1), (0, 8-2), (1, 8-1), (1, 8-2),(8-2, 0), (8-1, 1), (8-2, 1),(8-2, 8-1), (8-1, 8-2), (8-2, 8-2)]
      # penalty = sum(-5 for x,y in adjacents if board[x][y] == c)
      # my = self.score(board, c)
      # opp = self.score(board, self.opposite_color[c])
      # return my-opp + (my_corners-opp_corners)*25+ penalty + mobility*10 + score + my_corners*50

   def score(self, board, color):
    return sum(row.count(color) for row in board)

   def find_moves(self, board, color):
    moves_found = {}
    for i in range(len(board)):
        for j in range(len(board[i])):
            flipped_stones = self.find_flipped(board, i, j, color)
            if len(flipped_stones) > 0:
                moves_found.update({i*8+j: flipped_stones})
    return moves_found

   def find_flipped(self, board, x, y, c):
    if board[x][y] != ".":
        return []
    color = "O"
    if c == "#000000":
        color = "@"
    flipped_stones = []
    for incr in [[-1, -1], [-1, 0], [-1, 1], [0, -1], [0, 1], [1, -1], [1, 0], [1, 1]]:
        temp_flip = []
        x_pos = x + incr[0]
        y_pos = y + incr[1]
        while 0 <= x_pos < 8 and 0 <= y_pos < 8:
            if board[x_pos][y_pos] == ".":
                break
            if board[x_pos][y_pos] == color:
                flipped_stones += temp_flip
                break
            temp_flip.append([x_pos, y_pos])
            x_pos += incr[0]
            y_pos += incr[1]
    return flipped_stones

   def minimax(self, board, color, search_depth):
   # returns best "value"
      c = "O"
      if color == "#000000":
         c = "@"
      if search_depth == 0 or not self.find_moves(board, color):
         return self.evaluate(board, color)
      bestval = float('-inf') if color == self.black else float('inf')
      for move, flipped in self.find_moves(board, color).items():
         new_board = self.make_move(board, color, move, flipped)
         val = self.minimax(new_board, self.opposite_color[c], search_depth-1)
         if color == self.black:
            bestval = max(bestval, val)
         else:
            bestval = min(bestval, val)
      return bestval

class Best_AI_bot:
   def __init__(self):
      self.white = "O"
      self.black = "@"
      self.directions = [[-1, -1], [-1, 0], [-1, 1], [0, -1], [0, 1], [1, -1], [1, 0], [1, 1]]
      self.opposite_color = {self.black: self.white, self.white: self.black}
      self.x_max = 8
      self.y_max = 8

   def best_strategy(self, board, color):
      c = "O"
      if color == "#000000":
         c = "@"
      corners = [(0, 0), (0, 7), (7, 0), (7, 7)]
      adjacents = [(0, 1), (1, 0), (1, 1), (0, 6), (1, 6), (1, 7), (6, 0), (6, 1), (7, 1), (6, 6), (6, 7), (7, 6)]
      moves = self.find_moves(board, color)
      best = float('-inf')
      best_move = None
      for move, flipped in moves.items():
         coords = (move//8, move%8)
         if coords in corners: return coords,0
      # val = self.evaluate(coords, flipped, corners, adjacents)
      # if val > best:
      #    best = val
      #    best_move = coords
      count=0
      for move, flipped in moves.items():
         coords = (move//8, move%8)
         chips = len(flipped)
         if coords not in adjacents and chips>count:
            count = chips
            best_move = coords
      if best_move:
         return best_move, 0
      for move in moves:
         return (move//8, move%8), 0
      return None, 0

   def evaluate(self, coords, flipped, corners, adjacents):
      if coords in corners:
         return 1000 
      if coords in adjacents:
         return -100  
      return len(flipped)

   def score(self, board, color):
    return sum(row.count(color) for row in board)

   def stones_left(self, board):
      return sum(row.count(".") for row in board)

   def make_move(self, board, color, move, flipped):
      c = "O"
      if color == self.black:
         c = "@"
      new_board = [row[:] for row in board]
      x, y = move // 8, move%8
      new_board[x][y] = c
      for nx, ny in flipped:
         new_board[nx][ny] = c
      return new_board

   def find_moves(self, board, color):
      moves_found = {}
      for i in range(self.x_max):
         for j in range(self.y_max):
               flipped_stones = self.find_flipped(board, i, j, color)
               if flipped_stones:
                  moves_found[i * self.y_max + j] = flipped_stones
      return moves_found

   def find_flipped(self, board, x, y, c):
      if board[x][y] != ".":
         return []
      color = "O"
      if c == "#000000":
         color = "@"
      flipped_stones = []
      for incr in [[-1, -1], [-1, 0], [-1, 1], [0, -1], [0, 1], [1, -1], [1, 0], [1, 1]]:
         temp_flip = []
         x_pos = x + incr[0]
         y_pos = y + incr[1]
         while 0 <= x_pos < 8 and 0 <= y_pos < 8:
               if board[x_pos][y_pos] == ".":
                  break
               if board[x_pos][y_pos] == color:
                  flipped_stones += temp_flip
                  break
               temp_flip.append([x_pos, y_pos])
               x_pos += incr[0]
               y_pos += incr[1]
      return flipped_stones
    
   def minimax(self, board, color, search_depth):
      c = "O"
      if color == "#000000":
         c = "@"
      if search_depth == 0 or not self.find_moves(board, color):
         return self.evaluate(board, color)
      bestval = float('-inf') if color == self.black else float('inf')
      for move, flipped in self.find_moves(board, color).items():
         new_board = self.make_move(board, color, move, flipped)
         val = self.minimax(new_board, self.opposite_color[c], search_depth-1)
         if color == self.black:
            bestval = max(bestval, val)
         else:
            bestval = min(bestval, val)
      return bestval