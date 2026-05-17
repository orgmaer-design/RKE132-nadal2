#Veejoomise kalkulaator
#programm, mis küsib kasutajalt, kui palju klaase vett ta juba joonud on.
#Oletame, et üks klaas = 250 ml.
#Programm arvutab, mitu protsenti päevanormist on täidetud, ja annab tagasisidet.
print("Tere tulemast veejoomise kalkulaatorisse!")
glasses_drank = int(input("Mitu klaasi vett olete täna joonud? "))
total_glasses = 8  # Eeldame, et päevanorm on 8 klaasi
percent_drank = (glasses_drank / total_glasses) * 100
print(f"Olete joonud {percent_drank}% oma päevanormist.")
if percent_drank < 50:
    print("Joo rohkem vett, keha vajab seda!")
elif percent_drank < 100:
    print("Tubli, jätka samas vaimus!")
elif percent_drank >= 100:
    print("Suurepärane, oled oma päevase eesmärgi täitnud!")
    