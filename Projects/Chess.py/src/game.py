import pygame
from const import *
from board import Board
from square import *
from piece import *
from dragger import Dragger
from config import Config
from square import Square


class Game:
    def __init__(self):
        self.next_player = 'white'
        self.hovered_square = None
        self.board = Board()
        self.dragger = Dragger()
        self.config = Config()


    #show methods
    def show_bg(self, surface):
        
        theme = self.config.theme
        for row in range(rows):
            for col in range (cols):
                #color
                color = theme.bg.light if (row + col) % 2 == 0 else theme.bg.dark
                #rect
                rect = (col * sq_size, row * sq_size, sq_size, sq_size)
                #blit
                pygame.draw.rect(surface, color, rect)
                #row coordinates
                if col == 0:
                    #color
                    color = theme.bg.dark if row % 2 == 0 else theme.bg.light
                    #label
                    label = self.config.font.render(str(rows - row), 1, color)
                    label_pos = (5, 5+row*sq_size)
                    #blit
                    surface.blit(label, label_pos)

                #col coordinates
                if row == 7:
                    #color
                    color = theme.bg.dark if (row+col) % 2 == 0 else theme.bg.light
                    #label
                    label = self.config.font.render(Square.get_alphacol(col), 1, color)
                    label_pos = (col * sq_size + sq_size - 20, height - 20)
                    #blit
                    surface.blit(label, label_pos)




    def show_pieces(self, surface):
        for row in range(rows): #0 to 8, rows is from const
            for col in range(cols): #0 to 8, cols is from const
                
                if self.board.squares[row][col].has_piece():
                    #does it break at the first square w/o a piece? 
                    #maybe it only throws the error when it gets to the first square w/o a piece?
                    #looks like in the board class the self.squares r being initialized as none, but do they change?
                     
                    piece = self.board.squares[row][col].piece

                    #all pieces except dragger piece
                    if piece is not self.dragger.piece:
                        piece.set_texture(size=80)
                        img = pygame.image.load(piece.texture)

                        img_center = col*sq_size + sq_size // 2, row*sq_size + sq_size // 2

                        piece.texture_rect = img.get_rect(center = img_center)
                        surface.blit(img, piece.texture_rect)

    def show_moves(self, surface):

        theme = self.config.theme
        if self.dragger.dragging:
            piece = self.dragger.piece

            #loop all valid moves
            for move in piece.moves:
                #color
                color = theme.moves.light if (move.final.row + move.final.col) % 2 == 0 else theme.moves.dark
                #rect
                rect = (move.final.col * sq_size, move.final.row * sq_size, sq_size, sq_size)
                #blit
                pygame.draw.rect(surface, color, rect)

    def show_last_move(self, surface):

        theme = self.config.theme
        if self.board.last_move:   # its not supposed to have not equals but it wasnt working either way
            initial = self.board.last_move.initial
            final = self.board.last_move.final
            for pos in [initial, final]:
                #color
                color = theme.trace.light if (pos.row + pos.col) % 2 == 0 else theme.trace.dark
                #rect
                rect = (pos.col * sq_size, pos.row * sq_size, sq_size, sq_size)
                #blit
                pygame.draw.rect(surface, color, rect)

    def show_hover(self, surface):
        if self.hovered_square:
            #color
            color = (180, 180, 180)
            #rect
            rect = (self.hovered_square.col * sq_size, self.hovered_square.row * sq_size, sq_size, sq_size)
            #blit
            pygame.draw.rect(surface, color, rect, width=3)


    #other methods
    def next_turn(self):
        self.next_player = 'white' if self.next_player == 'black' else 'black'


    def set_hover(self, row, col):
        self.hovered_square = self.board.squares[row][col]

    def change_themes(self):
        self.config.change_theme()

    def play_sound(self, captured=False):
        if captured:
            self.config.capture_sound.play()
        else:
            self.config.move_sound.play()

    def reset(self):
        self.__init__()