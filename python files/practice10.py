import random

board = [[' ',' ',' '],
         [' ',' ',' '],
         [' ',' ',' ']]

computer_choices = ['1 1','1 2','1 3','2 1','2 2','2 3','3 1','3 2','3 3']
def game_board():
    print(1,board[0][0],"|",board[0][1],"|",board[0][2])
    print("  --+---+--")
    print(2,board[1][0],"|",board[1][1],"|",board[1][2])
    print("  --+---+--")
    print(3,board[2][0],"|",board[2][1],"|",board[2][2])
    print("  1   2   3 ")
    print()




def player1():
    while True:
        player1_choices = input("(X)Enter your choice (row column): ")
        a , b =player1_choices.split()
        a = int(a)
        b = int(b)
        a-=1
        b-=1
        if board[a][b] == ' ':
            board[a][b] = 'X'
            break
        else:
            print("Space is full!")
            
            

def player2():
    while True:
        player2_choices = random.choice(computer_choices)
        a , b =player2_choices.split()
        a = int(a)
        b = int(b)
        a-=1
        b-=1
        if board[a][b] == ' ':
            board[a][b] = 'O'
            break
        
            
def number_of_spaces():
    numberofspaces = 0
    for i in range(3):
        for j in range(3):
            if board[i][j] == ' ':
                numberofspaces+=1

    return numberofspaces

def checkwinner():
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2]:
            return board[i][0]
    for j in range(3):
        if board[0][j] == board[1][j] == board[2][j]:
            return board[0][j]
    if board[0][0] == board[1][1] == board[2][2] or board[2][0] == board[1][1] == board[0][2]:
        return board[1][1]     

    return ' '

while True:
    game_board()
    if number_of_spaces() != 0 and checkwinner() == ' ':
        
        player1()
        if number_of_spaces() == 0 or checkwinner() != ' ':
            break
   
        game_board()
        player2()
    else :
        break

game_board()
print("GAME IS OVER!")
if checkwinner() == 'X':
    print("PLAYER 1(X) WINS!")  
    
elif checkwinner() == 'O':
    print("COMPUTER(O) WINS!")
    
else: 
    print("IT IS A TIE!")
        
            
    
    

    