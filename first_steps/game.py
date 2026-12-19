import random


class Game:
    def __init__(self,max_attempts = 3) ->None:
        self.number = random.randint(1,10)
        self.max_attempts = max_attempts
        self.attempts = 0
        self.win = False

    def gues(self,number) -> str | bool:
        self.attempts += 1

        if number == self.number:
            self.win = True
            print('Congratulations, you win')
        elif number < self.number:
            print('The number is bigger')
        else:
            print('The number is smaller')


        if self.attempts == self.max_attempts and not self.win:
            print (f'Sorry your lost. The number is {self.number}')

game = Game()

while not game.win and game.attempts < game.max_attempts:
    number = int(input('Guess a number between 1  to 10: '))
    game.gues(number)



