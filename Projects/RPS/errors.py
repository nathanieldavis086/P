#print(record.read())
#os.remove("RPSRecord.txt")



#errors
#welcome sentence works
#asking user for their choice works
#not outputting winner, but never programmed that in the first place
#outputting quit choice properly
#quit option(sys exit) works
#need to add the wins, use the a in open method, so that if the file already exists it'll keep writing to it, and if it doesnt itll make one
#^thats wrong, it should make the file on creation of an object and keep score throughout the execution, then when the user presses quit it deletes it and exits
#also, it has to delete the file on selecting quitDONE
#Press p to play: p
#What'll it be: rock, paper, or scissors?r
#Traceback (most recent call last):
#  File "/Users/apple/Desktop/Projects/RPS/Main.py", line 32, in <module>
#    main.main_loop()
#  File "/Users/apple/Desktop/Projects/RPS/Main.py", line 18, in main_loop
#    game.add_win()
#  File "/Users/apple/Desktop/Projects/RPS/game.py", line 57, in add_win
#    self.record.open('RPSRecord.txt', 'a')
 #   ^^^^^^^^^^^^^^^^
#AttributeError: '_io.TextIOWrapper' object has no attribute 'open'
#apple@Nathaniels-Air RPS % 
#wtf is this
#restart isnt working
#its not opening the file or appending anything to it
#its also not registering the winner bc the turtle isnt opening
#no clue wtf is wrong
#just tried it, pressed p for play, p for paper, and the file drew L
#tried again, p for play, p for paper, and it printed the quit statement
#quit works ig, but might just be quitting w/o reading the input
#
#
#
#
#
#