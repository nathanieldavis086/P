import random
#import os
import turtle


class Game:

    def __init__(self):

        self.choices_list = ['rock', 'paper', 'scissors']
        self.winner = None # 0 is computer, 1 is person
        self.comp_choice = random.choice(self.choices_list)
        self.person_choice = None
        self.record = {}

    def get_choice(self):
        self.person_choice = input("What'll it be: rock, paper, or scissors? Press r for rock, p for paper, s for scissors: ")
        if self.person_choice[:1] == 'r':
            self.person_choice = self.choices_list[0]
        
        elif self.person_choice[:1] == 'p':
            self.person_choice = self.choices_list[1]

        elif self.person_choice[:1] == 's':
            self.person_choice = self.choices_list[2]
            

    def get_winner(self):
        #ties
        if self.comp_choice == self.person_choice:
            self.winner = None

        #comp wins
        if self.comp_choice == 'rock' and self.person_choice == 'scissors':
            self.winner = 0
        elif self.comp_choice == 'paper' and self.person_choice == 'rock':
            self.winner = 0
        elif self.comp_choice == 'scissors' and self.person_choice == 'paper':
            self.winner = 0

        #person wins
        if self.person_choice == 'rock' and self.comp_choice == 'scissors':
            self.winner = 1
        elif self.person_choice == 'paper' and self.comp_choice == 'rock':
            self.winner = 1
        elif self.person_choice == 'scissors' and self.comp_choice == 'paper':
            self.winner = 1

    def add_win(self, num_games):
        #append winner to dict
        if self.winner == 0:
            self.record[num_games] = 'computer'
        elif self.winner == 1:
            self.record[num_games] = 'you'
        elif self.winner == None:
            self.record[num_games] = 'tie'
        return str(self.record)

    def show_result(self):
        turtle.pensize(12)
        if self.winner == 1:
            #user win
            turtle.shape('circle')
            turtle.penup()
            turtle.goto(-200, 200)
            turtle.pendown()
            turtle.goto(-50, -200)
            turtle.goto(0, 200)
            turtle.goto(50, -200)
            turtle.goto(200, 200)
            turtle.done()
        elif self.winner == 0:
            #computer win
            turtle.shape('circle')
            turtle.penup()
            turtle.goto(-95, 200)
            turtle.pendown()
            turtle.goto(-95, -200)
            turtle.goto(95, -200)
            turtle.done()
        else:
            #tie
            turtle.shape('circle')
            turtle.penup()
            turtle.goto(-200, 75)
            turtle.pendown()
            turtle.goto(200, 75)
            turtle.penup()
            turtle.goto(-200, -75)
            turtle.pendown()
            turtle.goto(200, -75)
            turtle.done()


    def restart(self):
        self.__init__()