# Hjälp:
# en() - räknar antal bokstäver i en sträng
# isdigit() - returnerar sant om alla tecken är siffor
# isalpha() - returnerar sant om alla tecken är bokstäver
# upper()/lower() - ändrar skiftläge på en sträng 
'''
COLORS.PY: Color module

__author__  = "Namn Efternamn"
__version__ = "1.0.0"
__email__   = "namn.efternamn@elev.ga.ntig.se"
'''

class bcolors:
    PURPLE = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    DEFAULT = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

import time
import random
import sys
import os
# Test zone

# 1. Gör ett program som väntar på att användaren bara matar in bara siffror (alltså om man skriver något annat säger den till)
while True:
    while True:
        print(bcolors.DEFAULT + f"Vänligen skriv en siffra för att starta spelet, eller q för att avsluta spelet")

        game = input(bcolors.DEFAULT + f"Nummer: ")

        if game == "q" or game == "Q":
            print(bcolors.DEFAULT + f"Avslutar spelet")
            sys.exit()
        if not game.isdigit():
            print(bcolors.RED + f"Ogiltig inmatning, vänligen ange en siffra")
            continue
        if game.isdigit():
            os.system('cls')
            print(bcolors.DEFAULT + f"Startar spelet...")
            time.sleep(0.5)
            os.system('cls')
            print(bcolors.DEFAULT + f"Startar spelet..")
            time.sleep(0.5)
            os.system('cls')
            print(bcolors.DEFAULT + f"Startar spelet...")
            time.sleep(0.5)
            os.system('cls')
            print(bcolors.DEFAULT + f"Startar spelet..")
            time.sleep(0.8)
            break
    #...


    # 2. Gör ett litet högsta/lägsta talet spel (mellan 1-13) som du kan avsluta med ‘q’ men som du också kan skriva siffor
    number = random.randint(1, 13)
    print(bcolors.GREEN + f"Gissa talet mellan 1-13, du får veta ifall din gissning är för låg eller stor, du avslutar genom att skriva (q)")
    timing = 0

    while True:

        guess = input(bcolors.GREEN + f"Gissning: ").lower()

        if guess == "q":
            print(bcolors.DEFAULT + f"Avslutar spelet..")
            time.sleep(1)
            sys.exit()

        if not guess.isdigit():
            print(bcolors.RED + f"Ogiltig inmatning, vänligen ange en siffra")
            continue

        guess = int(guess)

        if 1 > guess or guess > 13:
            print(bcolors.RED + f"Du kan inte ange ett tal som är mindre än 1 eller större än 13")
            continue
        if guess == number:
            timing +=1
            print(f"Du gissade rätt efter {timing} försök!")
            break
        elif guess > number:
            print(bcolors.BLUE + f"För stort")
            timing +=1
        elif guess < number:
            print(bcolors.PURPLE + f"För litet")
            timing +=1
        else:
            print("Ogiltig inmatning, försök igen.")
    # type: ignore Klar


    # 3. Skriv ut en viss längd av ett ord (word[:10])
    print(bcolors.DEFAULT + f"Skriv hur många bokstäver du vill, det kommer alltid kapas ifall det är längre än 10 bokstäver eller siffror")
    while True:
        name = input(bcolors.DEFAULT + f"Ord: ")

        if name.isdigit():
            print(bcolors.RED + f"Ogiltig inmatning, använd inte siffror")
            continue
        else:
            print(bcolors.DEFAULT + name[:10])
            break


    # 4. Gör ett program som kapar ord om det är för långt 
    #     - gör så det läggs till “...” om ordet är för långt.
    print("Ifall du skriver något över 10 bokstäver så kommer den skriva 3 punkter vid slutet")
    word = input("Ord: ")
    if len(word) > 10:
        print(word + "...")
    elif len(word) < 10:
        print(word)


    # 5. Extra: Använd minst två olika metoder ovan i ett eget program. En av metoderna måste vara upper eller lower.
    print(bcolors.DEFAULT + f"Skriv något så förvandlar jag det till stora bokstäver och kapar ifall det är över 10 bokstäver, inga siffror")
    while True:
        caps = input(bcolors.DEFAULT + "Ord: ")

        if not caps.isalpha():
            print(bcolors.RED + "Använd bokstäver endast")
            continue

        print(bcolors.DEFAULT + caps[:10].upper())
        break


    print(bcolors.DEFAULT + f"Skriv 1 för att köra om programmet, skriv 2 för att avsluta")
    while True:
        quitting = input(bcolors.DEFAULT + f"Quit/Continue: ")

        if quitting == "1":
                print(bcolors.DEFAULT + f"Startar om programmet..")
                time.sleep(1.5)
                break
            
        elif quitting == "2":
                print(bcolors.DEFAULT + f"Avslutar programmet..")
                time.sleep(1.5)
                sys.exit()

        else:
                print(bcolors.RED + f"Ogiltig inmatning, försök igen")