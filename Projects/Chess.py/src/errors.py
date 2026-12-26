#Traceback (most recent call last):
#  File "/Users/apple/Desktop/Chess.py/src/main.py", line 100, in <module>
 #   main.mainloop()
 # File "/Users/apple/Desktop/Chess.py/src/main.py", line 81, in mainloop
  #  game.show_pieces(screen)
 # File "/Users/apple/Desktop/Chess.py/src/game.py", line 35, in show_pieces
  #  if self.board.squares[row][col].has_piece():
   #    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
#AttributeError: 'NoneType' object has no attribute 'has_piece'
#apple@Nathaniels-Air Chess.py % 
#
#has_piece() method in square class, only self parameter
#first in game class, says that theres nothing attached to the square
#not only should there be a piece there, the method should work even if there wasn't
#now it only works for pawns, but the game closes as soon as button goes up
#both sides of pawns works with showing valid moves and moving the pawn
#The other pieces work as well, including potential captures
#but why tf is it closing right after the move
#does that have anything to do w the error?
#could it be a problem with the input
#tracking input...
# it was .piece missing in console board move update, board class, move() method, lines 22 and 23
#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW
#Traceback (most recent call last):
#  File "/Users/apple/Desktop/Chess.py/src/main.py", line 125, in <module>
#    main.mainloop()
# File "/Users/apple/Desktop/Chess.py/src/main.py", line 29, in mainloop
#    game.show_last_move(screen)
#  File "/Users/apple/Desktop/Chess.py/src/game.py", line 94, in show_last_move
#    if self.board.last_move:   # its not supposed to have not equals but it wasnt working either way
#       ^^^^^^^^^^^^^^^^^^^^
#AttributeError: 'Board' object has no attribute 'last_move'
#idk maybe try to figure it out, but no big deal
#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW#NEW
#knights not working, kings not working
#valid moves not working for either
#cant move, cant see valid moves
#checks work tho, had a pawn check and couldnt move any pieces except for valid ones
#
#
#
#