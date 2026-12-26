from game import Game
import sys
import os

class Main:

    print("\n\nWelcome to rock, paper, scissors according to davisnat086.\n\n")

    def __init__(self):
        self.game = Game()

    def main_loop(self):
        game = self.game
        num_of_games = 0
        play_choice = input('Press p to play: ')

        while play_choice.lower() == 'p':
            num_of_games += 1
            game.get_choice()
            print("The computer chose " + game.comp_choice)
            game.get_winner()
            game.show_result()
            quit_choice = input("Play again? Press r to go again, q to quit: ")
            if quit_choice == 'q':
                print("Here's how you did: ")
                print("\n" + game.add_win(num_of_games))
                sys.exit()

            if quit_choice == 'r':
                game.restart()
                
            
        else:
            print("Have a good one!")
            sys.exit()
            

main = Main()
main.main_loop()