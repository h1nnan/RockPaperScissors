import random

obj = ["ROCK", "PAPER", "SCISSORS"]
playAgain = True
oneMoreRound = True


while oneMoreRound:
    rule = int(input("Do you want to play first too 1 or 3 points (1/3)?"))
    robot = 0
    player = 0
    while playAgain:
        pObj = random.choice(obj)
        yourObj = str(input("Rock, Paper, Scissors: ").upper())
        try:
            if yourObj == pObj:
                print("Draw")
            elif yourObj[0] == "P" and pObj[0] == "R" or yourObj[0] == "R" and pObj[0] == "S" or yourObj[0] == "S" and pObj[0] == "P":
                print("Point for Player")
                player += 1
            else:
                print("Point for Robot")
                robot += 1

            if player == rule:
                print("Player Wins")
                playAgain = False
            elif robot == rule:
                print("Robot Wins")
                playAgain = False



        except :
            print("Dude....Rock,Paper, Scissors....It's not that dificult...")

    agree = input("Do you want to play again (y/n)?")
    playAgain = True if agree == "y" else False
    oneMoreRound = False if agree == "n" else True




