###Sidequest Generator
import random
import sys
import time
majormotionpicturefilms = {
    "Doug":{
        "Release Date": "Evil Dave",
        "Link": "Ocarina of Time",
        "Used?": True
    },
    "Matt":{
        "Jane": "She Early",
        "Don Quixote": "LIMBUS COMPANIIIIIII"
    }
}
cardboardcollectibles = {
    "Hare Apparent":{
        "Type": "Rabbit",
        "Pack": "Foundations",
        "Used?": True
    },
    "Place":{
        "I": "Cant be",
        "bothered": "finishing this rn"
    }
}
actsofhitkoreangachapartturnbasedrpgpartvisualnovelvideogamelimbuscompany = {
    "4-48":{
        "Description": "Spicebush",
        "Used?": True
    },
    "5-30":{
        "Description": "Ricardo",
        "Used?": False
    }
}
stages = ["4-48", "5-30"]
cards = ["Hare Apparent", "Place"]
vids = ["Doug", "Matt"]
def menu():
    while True:
        action = str(input("Actions Available: \n Enter: \n R. To roll for your inspiration \n Q. To quit \n Choose now: ")).lower()
        if action == "r":
            print("You have chosen to roll!")
            gamba()
            time.sleep(5)
        elif action == "q":
            print("You have chosen to quit!")
            sys.exit("Goodbye, User!")
        else:
            print("Uh oh! I don't think that's a valid input! I'm gonna need you to try that again!")
            time.sleep(2)


def gamba():
    while True:
        vidchoice = ""
        cardchoice = ""
        stagechoice = ""
        reroll = "n"      
        while True:
            try:
                action = int(input("Actions Available: \nEnter: \n 1. To receive a Matt Storer video only\n 2. To receive a Magic: The Gathering card only\n 3. To receive a Limbus Company Stage only\n 4. To receive both a Matt Storer video and a Magic card\n 5. To receive all 3 sources at once \nChoose Here: "))
                time.sleep(1)
                print("Rolling...")
                time.sleep(5)        
            except:
                action = 0
            if action == 1:
                vidchoice = random.choice(vids)
                print(f"You have received:\nVideo: {vidchoice}\n Release Date: {majormotionpicturefilms[vidchoice]["Release Date"]}\n Link: {majormotionpicturefilms[vidchoice]["Link"]}")
                time.sleep(3)
            elif action == 2:
                cardchoice = random.choice(cards)
                print(f"You have received:\nCard: {cardchoice}\n Type: {cardboardcollectibles[cardchoice]["Type"]}\n Pack: {cardboardcollectibles[cardchoice]["Pack"]}")
                time.sleep(3)
            elif action == 3:
                stagechoice = random.choice(stages)
                print(f"You have received:\nStage: {stagechoice}\n Description: {actsofhitkoreangachapartturnbasedrpgpartvisualnovelvideogamelimbuscompany[stagechoice]["Description"]}")
                time.sleep(3)
            elif action == 4:
                vidchoice = random.choice(vids)
                cardchoice = random.choice(cards)
                print("You have received: ")
                time.sleep(1)
                print(f"Matt Storer Video: \nVideo: {vidchoice}\n Release Date: {majormotionpicturefilms[vidchoice]["Release Date"]}\n Link: {majormotionpicturefilms[vidchoice]["Link"]}")
                time.sleep(2)
                print(f"Magic: the Gathering Card:\nCard: {cardchoice}\n Type: {cardboardcollectibles[cardchoice]["Type"]}\n Pack: {cardboardcollectibles[cardchoice]["Pack"]}")
                time.sleep(3)
            elif action == 5:
                vidchoice = random.choice(vids)
                cardchoice = random.choice(cards)
                stagechoice = random.choice(stages)
                print("You have received: ")
                time.sleep(1)
                print(f"Matt Storer Video: \nVideo: {vidchoice}\n Release Date: {majormotionpicturefilms[vidchoice]["Release Date"]}\n Link: {majormotionpicturefilms[vidchoice]["Link"]}")
                time.sleep(2)
                print(f"Magic: the Gathering Card:\nCard: {cardchoice}\n Type: {cardboardcollectibles[cardchoice]["Type"]}\n Pack: {cardboardcollectibles[cardchoice]["Pack"]}")
                time.sleep(2)
                print(f"You have received:\nStage: {stagechoice}\n Description: {actsofhitkoreangachapartturnbasedrpgpartvisualnovelvideogamelimbuscompany[stagechoice]["Description"]}")
                time.sleep(5)
            else:
                print("Uh oh! I don't think that's a valid input! I'm gonna need you to try that again!")
                time.sleep(2)
            break
        if action != 0:
            deletequestionmark = str(input("Would you like to remove the item(s) you received from the pool?\n Enter d to delete \n Enter N to not delete\n Enter here: ")).lower()
            time.sleep(1)
            if deletequestionmark == "d":
                print("Deleting now...")
                try:
                    vids.remove(vidchoice)
                except:
                    pass
                try:
                    cards.remove(cardchoice)
                except:
                    pass
                try:
                    stages.remove(stagechoice)
                except:
                    pass
                time.sleep(3)
            else: 
                print("Item(s) not deleted!")
                time.sleep(2)
            while True:
                reroll = str(input("Would you like to reroll or return to the menu?\nEnter:\n R. to reroll\n M. to return to the menu\nEnter here: ")).lower()
                time.sleep(1)
                if reroll != "m" and reroll != "r":
                    print("Uh oh! I don't think that's a valid input! I'm gonna need you to try that again!")
                    time.sleep(2)
                else:
                    break 
            if reroll != "r":
                print("Returning to main menu...")
                time.sleep(3)
                break
            else:
                print("Returing to roll menu")
                time.sleep(2)




print("Welcome to the Inspiration Generator! \n This program will allow you to select from a variety of categories, which will give you a random individual value within for inspiration in your next DnD campaign!")
time.sleep(2)
menu()