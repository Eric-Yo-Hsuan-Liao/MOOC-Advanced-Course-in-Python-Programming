

import random

class WordGame():
    def __init__(self, rounds: int):
        self.wins1 = 0
        self.wins2 = 0
        self.rounds = rounds

    def round_winner(self, player1_word: str, player2_word: str):
        # determine a random winner
        return random.randint(1, 2)

    def play(self):
        print("Word game:")
        for i in range(1, self.rounds+1):
            print(f"round {i}")
            answer1 = input("player1: ")
            answer2 = input("player2: ")

            if self.round_winner(answer1, answer2) == 1:
                self.wins1 += 1
                print("player 1 won")
            elif self.round_winner(answer1, answer2) == 2:
                self.wins2 += 1
                print("player 2 won")
            else:
                pass # it's a tie

        print("game over, wins:")
        print(f"player 1: {self.wins1}")
        print(f"player 2: {self.wins2}")

class LongestWord(WordGame):
    def __init__(self, rounds: int):
        super().__init__(rounds)
    
    def round_winner(self, player1_word: str, player2_word: str):
        length1 = len(player1_word)
        length2 = len(player2_word)
        if length1 > length2:
            return 1
        elif length2 > length1:
            return 2

class MostVowels(WordGame):
    def __init__(self, rounds: int):
        super().__init__(rounds)

    def round_winner(self, player1_word, player2_word):
        vowels = 'aeiou'
        num_vow1 = 0
        num_vow2 = 0
        word1_list = list(player1_word)
        word2_list = list(player2_word)
        for i in word1_list:
            if i in vowels:
                num_vow1 += 1
        for i in word2_list:
            if i in vowels:
                num_vow2 += 1
        if num_vow1 > num_vow2:
            return 1
        elif num_vow2 > num_vow1:
            return 2

class RockPaperScissors(WordGame):
    def __init__(self, rounds):
        super().__init__(rounds)
    
    def round_winner(self, player1_word, player2_word):
        moves = ['rock', 'scissors', 'paper']
        if player1_word not in moves:
            return 2
        if player2_word not in moves:
            return 1
        if player1_word and player2_word not in moves:
            return 0
        
        if player1_word == 'rock' and player2_word == 'rock':
            return 0
        elif player1_word == 'paper' and player2_word == 'paper':
            return 0
        elif player1_word == 'scissors' and player2_word == 'scissors':
            return 0
        
        elif player1_word == 'rock' and player2_word == 'paper':
            return 2
        elif player1_word == 'rock' and player2_word == 'scissors':
            return 1
        
        elif player1_word == 'paper' and player2_word == 'rock':
            return 1
        elif player1_word == 'paper' and player2_word == 'scissors':
            return 2
        
        elif player1_word == 'scissors' and player2_word == 'rock':
            return 2
        elif player1_word == 'scissors' and player2_word == 'paper':
            return 1
    

p = RockPaperScissors(4)
p.play()