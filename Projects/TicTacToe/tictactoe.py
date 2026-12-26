import sys
import pygame
from const import *
import numpy as np
import random
import copy

#pygame
pygame.init()
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("System.out.println(\"huh?\")")
screen.fill(bg_color)


class Board:
    def __init__(self):
        self.squares = np.zeros( (rows,cols) )
        self.empty_squares = self.squares
        self.marked_squares = 0

    def final_state(self, show=False):
        '''
            @return 0 if there is no win yet
            @return 1 if player 1 wins
            @return 2 if player 2 wins
        '''
        #vertical wins
        for col in range(cols):
            if self.squares[0][col] == self.squares[1][col] == self.squares[2][col] != 0:
                if show:
                    iPos = (col * sq_size + sq_size // 2, 20)
                    fPos = (col * sq_size + sq_size // 2, height - 20)
                    pygame.draw.line(screen, line_color, iPos, fPos, straight_width)      #in progress
                return self.squares[0][col]
            
        #horizontal wins
        for row in range(rows):
            if self.squares[row][0] == self.squares[row][1] == self.squares[row][2] != 0:
                if show:
                    iPos = (20, row * sq_size + sq_size // 2)
                    fPos = (width - 20, row * sq_size + sq_size // 2)
                    pygame.draw.line(screen, line_color, iPos, fPos, straight_width)
                return self.squares[row][0]
            
        #descending diagonal wins
        if self.squares[0][0] == self.squares[1][1] == self.squares[2][2] != 0:
            if show:
                iPos = (20, 20)
                fPos = (width - 20, height - 20)
                pygame.draw.line(screen, line_color, iPos, fPos, diag_width)
            return self.squares[1][1]
        
        #ascending diagonal lines
        if self.squares[2][0] == self.squares[1][1] == self.squares[0][2] != 0:
            if show:
                iPos = (20, height - 20)
                fPos = (width - 20, 20)
                pygame.draw.line(screen, line_color, iPos, fPos, diag_width)
            return self.squares[1][1]
        
        #undecided if theres a win
        return 0

    
    def mark_square(self, row, col, player):
        self.squares[row][col] = player
        self.marked_squares += 1

    def empty_square(self, row, col):
        return self.squares[row][col] == 0
    
    def get_empty_squares(self):
        empty_squares = []
        for row in range(rows):
            for col in range(cols):
                if self.empty_square(row, col):
                    empty_squares.append( (row, col) )

        return empty_squares
    
    def is_full(self):
        return self.marked_squares == 9

    def is_empty(self):
        return self.marked_squares == 0




class AI:

    def __init__(self, level=1, player=2):
        self.level = level
        self.player = player

    def rnd(self, board):
        empty_squares = board.get_empty_squares()
        idx = random.randrange(0, len(empty_squares))
        
        return empty_squares[idx] #row, col
    
    def minimax(self, board, maxxing):
        #terminal cases(win, lose, draw)
        case = board.final_state()

        #player 1 wins
        if case == 1: return 1, None #eval, move
        #player 2 wins
        if case == 2: return -1, None #eval, move
        elif board.is_full(): return 0, None #eval, move

        if maxxing:
            max_eval = -100
            best_move = None
            empty_squares = board.get_empty_squares()

            for (row, col) in empty_squares:
                temp_board = copy.deepcopy(board)
                temp_board.mark_square(row, col, 1)
                eval = self.minimax(temp_board, False)[0]
                if eval > max_eval:
                    max_eval = eval
                    best_move = (row, col)

            return max_eval, best_move

        elif not maxxing:
            min_eval = 100
            best_move = None
            empty_squares = board.get_empty_squares()

            for (row, col) in empty_squares:
                temp_board = copy.deepcopy(board)
                temp_board.mark_square(row, col, self.player)
                eval = self.minimax(temp_board, True)[0]
                if eval < min_eval:
                    min_eval = eval
                    best_move = (row, col)

            return min_eval, best_move



    def eval(self, main_board):
        if self.level == 0:
            #random choice
            eval = 'random'
            move = self.rnd(main_board)
        else:
            #minimax bitch
            eval, move = self.minimax(main_board, False)

        print(f'AI has chosen to mark the square at: {move} \nWin probability evaluation: {eval}\n\n')

        return move #row, col


class Game:

    def __init__(self):
        self.board = Board()
        self.ai = AI()
        self.player = 2  #1 is (x)es, 2 is (o)s
        self.game_mode = 'ai' #or ai
        self.in_progress = True #if the game is still happening, so if board is not full and theres no win yet
        self.show_lines()

    def show_lines(self):
        #background fill
        screen.fill(bg_color)
        #vert
        pygame.draw.line(screen, line_color, (sq_size, 0), (sq_size, height), line_width)
        pygame.draw.line(screen, line_color, (width - sq_size, 0), (width - sq_size, height), line_width)
        #horiz
        pygame.draw.line(screen, line_color, (0, sq_size), (width, sq_size), line_width)
        pygame.draw.line(screen, line_color, (0, height - sq_size), (width, height-sq_size), line_width)

    def draw_fig(self, row, col):
        if self.player == 1:
            #draw an x
            #first line
            start_first = (col * sq_size + offset, row * sq_size + offset)
            end_first = (col * sq_size + sq_size - offset, row * sq_size + sq_size - offset)
            pygame.draw.line(screen, line_color, start_first, end_first, line_width+5)
            #second line
            start_second = (col * sq_size + offset, row * sq_size + sq_size - offset)
            end_second = (col * sq_size + sq_size - offset, row * sq_size + offset)
            pygame.draw.line(screen, line_color, start_second, end_second, line_width+5)
        elif self.player == 2:
            #draw an o
            center =  (col * sq_size + sq_size // 2, row * sq_size + sq_size // 2)
            pygame.draw.circle(screen, line_color, center, radius, line_width)

    def make_move(self, row, col):
        self.board.mark_square(row, col, self.player)
        self.draw_fig(row, col)
        self.proximo()

    def proximo(self):
        self.player = self.player % 2 + 1

    def change_game_mode(self):
        self.game_mode = 'ai' if self.game_mode == 'pvp' else 'pvp'

    def is_over(self):
        return self.board.final_state(show=True) != 0 or self.board.is_full()

    def reset(self):
        self.__init__()


#main
def main():
    
    game = Game()
    board = game.board
    ai = game.ai

    #main loop
    while True:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                pos = event.pos
                row = pos[1] // sq_size
                col = pos[0] // sq_size

                if board.empty_square(row, col) and game.in_progress:         
                    game.make_move(row, col)

                    if game.is_over():
                        game.in_progress = False

            if event.type == pygame.KEYDOWN:

                #g-game mode
                if event.key == pygame.K_g:
                    game.change_game_mode()

                #r-restart
                if event.key == pygame.K_r:
                    game.reset()
                    board = game.board
                    ai = game.ai

                #0 - random ai
                if event.key == pygame.K_0:
                    ai.level = 0
                
                #1 - real ai
                if event.key == pygame.K_1:
                    ai.level = 1


        
        #separate from for loop
        if game.game_mode == 'ai' and game.player == ai.player and game.in_progress:
            #update screen
            pygame.display.update()

            #ai methods
            row, col = ai.eval(board)
            game.make_move(row, col)

            if game.is_over():
                game.in_progress = False

        pygame.display.update()



main()