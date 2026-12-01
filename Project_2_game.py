import turtle 
import random


options = ('rock', 'paper', 'scissors')
playing = True

def final_score(color, message): 

    t = turtle.Turtle() 
    screen = turtle.Screen() 
    t.clear() 
    t.hideturtle()  
    t.penup() 
    screen.bgcolor(color)  
    t.goto(0, 50)  
    t.write(message, align="center", font=("Courier", 36, "bold"))  
    t.goto(0, -120)  
    t.write(f'Player:{P_score}\nComputer:{C_score}', align="center", font=("Courier", 20,  "bold")) 
    screen.mainloop() 


while playing == True:
    P_score = 0
    C_score = 0
    while C_score < 3 and P_score < 3:

        player = None
        computer = random.choice(options)
        while player not in options:
            player = input('Please choose rock, paper, scissors: ').lower()

        print(f'Player chose: {player}')
        print(f'Computer chose: {computer}')

        if player == computer:
            print('It is a tie!')
        elif player == 'rock' and computer == 'scissors':
            P_score += 1
            print('Player wins!')
        elif player == 'paper' and computer == 'rock':
            P_score += 1
            print('Player wins!')
        elif player == 'scissors' and computer == 'paper':
            P_score += 1
            print('Player wins!')
        else:
            C_score += 1
            print('Computer wins')

        print(f'Player:{P_score}')
        print(f'Computer:{C_score}')

    if C_score == 3:
        print('Computer wins! Try again ') 
        final_score("salmon", "Computer wins!") 

    if P_score == 3:
        print('Congrats! You won!') 
        final_score("lightgreen", "Congratulations,\nyou are the winner!") 
    
    answer = input('Would you like to play again? (yes/no): ').lower()
    if answer != 'yes':
        playing = False
