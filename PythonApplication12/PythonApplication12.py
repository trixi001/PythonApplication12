from random import *
ostud=["piim", "sai", "leib", "õunad", "juust"]
hinnad=[]
for i in range(len(ostud)):
    hind=round(uniform(0.5, 3), 2)
    hinnad.append(hind)
print("Tere tulemast ostunimekirja programmi!")
print("Meil on: " ,ostud)
print("Hinnad on: ", hinnad)
for i in range(len(ostud)):
    print(f"{ostud[i]} - {hinnad[i]} €")
ostukorv=[]
for ost in ostud:
    vastus=input(f"kas soovid osta {ost}? (jah/ei): ")
    if kogus.isdigit():
        kogus=int(kogus)
        summa=kogus*hinnad[ostud.index(ost)]
        ostukorv.append((ost, kogus, hinnad[ostud.index(ost)]), summa)
        break
#mõelge mis toimub kui vastus on "ei" või midagi muud, siis jätkame järgmise tootega
    elif vastus.lower()=="ei":
        continue
    else:
        print("vale sisend! palun sisesta 'jah' või 'ei'.")
        continue
kokku = 0
for ost in ostukorv:
    kokku += ost[3]
print("Tšekk:")
for ost in ostukorv:
    print(f"{ost[0]} - {ost[1]} tk - {ost[2]} € - {ost[3]} €")
print(f"Kokku: {kokku} €")
# Lisa lõppu kett, algusesse munad, eemalda leib. Sorteeri tähestiku järgi ja väljasta iga toode eraldi real numbriga.
ostud.append("kett")
ostud.insert(0, "munad") # lisame algusesse
ostud.remove("leib") # eemaldame leiva
ostud.sort() # sorteerime tähestiku järgi
for i, toode in enumerate(ostud, 1):
    print(f"{i}. {toode}")
#2. Hinded
#Antud on hinnete list.
#Väljasta hinnete arv, keskmine (kaks komakohta), parim ja halvim hinne ning mitu viit on.
hinded = [3, 5, 4, 2, 5, 1, 4, 5, 3, 2]
print("Hinnete arv:", len(hinded))
print("Keskmine hinne:", round(sum(hinded) / len(hinded), 2))
print("Parim hinne:", max(hinded))
print("Halvim hinne:", min(hinded))
print("Viite on:", hinded.count(5))
#3. Nädalapäev
# Salvesta nädalapäevade nimed listi.
# Küsi number 1-7 ja väljasta vastav päev ilma if-elif-ahelata, kasutades indeksit. Kontrolli, et number oleks õiges vahemikus.
nädalapäevad = ["Esmaspäev", "Teisipäev", "Kolmapäev", "Neljapäev", "Reede", "Laupäev", "Pühapäev"]
while True:
    päev = input("Sisesta nädalapäeva number (1-7): ")
    if päev.isdigit():
        päev = int(päev)
        if 1 <= päev <= 7:
            print("Nädalapäev:", nädalapäevad[päev - 1])
            break
        else:
            print("Vale number! Palun sisesta number vahemikus 1-7.")
    else:
        print("Vale sisend! Palun sisesta number.")
#4. Viis arvu
# Küsi kasutajalt 5 arvu ja salvesta need listi.
# Väljasta list sisestamise järjekorras, tagurpidi ja kasvavalt sorteerituna.
arvud = []
for i in range(5):
    while True:
        arv = input(f"Sisesta {i+1}. arv: ")
        try:
            arvud.append(int(arv))
            break
        except ValueError:
            print("Vale sisend! Palun sisesta arv.")
print("Sisestamise järjekorras:", arvud)
print("Tagurpidi:", arvud[::-1])
print("Kasvavalt:", sorted(arvud))
# 5. Paaris ja paaritu
# Loo 10 juhusliku arvuga list (1-100). (randint(1, 100))
# Jaga arvud kahte uude listi: paarisarvud ja paaritud arvud.
# Väljasta mõlemad listid ja nende pikkused.
arvud=[]
paaris=[]
paaritu=[]


