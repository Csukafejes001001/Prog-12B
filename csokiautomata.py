#IMPORT
import subprocess

from colorama import Fore


#GLOBÁLIS VÁLTOZÓK
menu_elemek = [[11, "Coca Cola", 750],
               [12, "Fanta", 750],
               [13, "Pipisi", 650],
               [31, "Milka MAX", 1000],
               [32, "Kitkat", 350],
               [33, "Mars", 400]
               ]

menu_elem_kodok = []


#FÜGGVÉNYEK
def menu():
    
    subprocess.run("cls", shell=True)
    
    print(f"A választék:")
    
    print(f"{'Kód':4} {'Termék':25} {'Ár':>6} Ft")
    print(f"=" * 40)
    
    for m in menu_elemek:
        print(f"{m[0]:4} {m[1]:25} {m[2]:>6} Ft")




def main():
    menu()
    valasz = int(input("\nMit szeretnél?: "))
    print(f"{'-' * 40}")

    jo_valasztas = False
    i = 0
    while i < len(menu_elemek) and menu_elemek[i][0] != valasz:
        i += 1

    if i < len(menu_elemek):
        jo_valasztas = True

    while not jo_valasztas:
        menu()
        valasz = int(input("\nMit szeretnél?: "))
        print(f"{'-' * 40}")
        
        jo_valasztas = False

        i = 0
        while i < len(menu_elemek) and menu_elemek[i][0] != valasz:
            i += 1
        
        if i < len(menu_elemek):
            jo_valasztas = True

    ar = menu_elemek[i][2]

    osszeg = 0

    while osszeg <= ar:
        osszeg += int(input("Beobott összeg!: "))

    print("Vedd el a választott terméket!")

    visszajaro = osszeg - ar

    cimletek = [1000, 500, 200, 100, 50]

    print(f"Visszajáró összege: {visszajaro} Ft")

    for c in cimletek:
        db = visszajaro // c
        visszajaro -= (c*db)
        if db > 0:
            print(f"{c} Ft {db} darab")

#main()

print("csokiautomata: ", __name__)
input()

#main guard
if __name__ == "__main__":
    main()
    #pass
















