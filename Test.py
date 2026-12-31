import random

def game():
    score = random.randint(1,60)
    print("Current Score : ",score)

    with open("highscore.txt","r") as f:
        hiscore = f.read()

        if(hiscore != ""):
            hiscore = int(hiscore)
        else:
            hiscore = 0

        if(score > hiscore):
            with open("highscore.txt","w") as f:
                f.write(str(score))
        else:
            print("Old High Score : ",hiscore)

game()