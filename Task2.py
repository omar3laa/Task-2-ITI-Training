import random as rd
def get_user_choice():
    choices = ["rock", "paper", "scissors"]
    while True:  
        user_choice=input("Rock,Paper,or Scissors? ").lower()
        if user_choice in choices:
            return user_choice
        else:
            print("Invalid choice!")
def get_computer_choice():
    return rd.choice(["rock","paper","scissors"]) 
def determine_winner(user, computer):
    if user==computer: return "No one won"
    elif (user=="rock" and computer=="scissors") or  \
    (user=="paper" and computer=="rock") or (user=="scissors" and computer=="paper"):
        return "You Win!"
    else : 
        return "computer win!"
UserScore , computerScore =0 , 0
while True:
    user=get_user_choice()
    computer=get_computer_choice()
    print(f"computer choice :{computer}")
    res=determine_winner(user,computer)
    print (res)
    if res=="You Win!":
        UserScore+=1
    elif res=="computer win!":
        computerScore+=1
    print(f"Score : you---> {UserScore} -- Computer ---> {computerScore}")
    ch=input("Play again? (y/n):")
    if ch !='y':
        print("End Game\nThank You!")
        break