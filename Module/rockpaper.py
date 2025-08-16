#  Rock paper game
# rock vs paper--->paper win
# rock vs scissor-->rock win                       
# paper vs scissor--> scissor win
import random
l=["rock","scissor","paper"]
while True:
    ccount=0
    ucount=0
    uc=int(input(
    '''
    Game Start.....
    1.Yes
    2.No | Exit
    '''))
    if uc==1:
        for a in range(1,6):
            userInput=int(input(
               '''
    1.Rock
    2. Scissor
    3.Paper
               '''))
            if userInput==1:
                uchoice='rock'
            elif userInput==2:
                uchoice='scissor'
            elif userInput==3:
                uchoice='paper'
            Cchoce=random.choice(l)
            if Cchoce == uchoice:
                print("Computer Choice",Cchoce)
                print("Your Choice",uchoice)
                print("Game draw")
                ucount=ucount+1
                ccount=ccount+1
            
            elif (uchoice=="rock" and Cchoce=="scissor") or(uchoice=="paper"and Cchoce=="rock") or(uchoice=="scissor" and Cchoce=="paper"):
                print("Computer Choice",Cchoce)
                print("Your Choice",uchoice)
                ucount=ucount+1
                print("You Win")
            else:
                print("Computer Choice",Cchoce)
                print("Your Choice",uchoice)
                print("Computer Win")
                ccount=ccount+1
        if ucount==ccount:
            print("Final Game Draw......")
            print("user Score",ccount)
            print("Computer Score",ccount)
        elif ucount>ccount:
            print("You Win Game......")
            print("user Score",ccount)
            print("Computer Score",ccount)
        else:
            print("Computer Win Game......")
            print("user Score",ccount)
            print("Computer Score",ccount)
        
    else:
        break
       
       
       
       
       
       
       
       
       
       
       
       
       
       