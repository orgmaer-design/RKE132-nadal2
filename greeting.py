#Tervitus
#Programm küsib kasutajalt tema perekonnanime ja sugu (m/n).
#Kui kasutaja on mees (m), siis programm tervitab teda: "Tere, härra [perekonnanimi]!".
#Kui kasutaja on naine (n), siis programm tervitab teda: "Tere, proua [perekonnanimi]!".
#Kui kasutaja sisestab midagi muud, siis programm tervitab teda: "Tere tulemast, [perekonnanimi]! Sugu ei olegi tähtis."

surname = input("Palun sisesta oma perekonnanimi: ")
gender = input("Palun sisesta oma sugu (m/n): ")
if gender == "m":
    print(f"Tere, härra {surname}!")
elif gender == "n":
    print(f"Tere, proua {surname}!")
else:
    print("Tere tulemast, " + surname + "!" + " Sugu ei olegi tähtis.")
    