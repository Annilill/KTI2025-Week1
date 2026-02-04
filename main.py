#kirjutada programm, mis küsib kasutajalt nime ja tervitab teda nimepidi.

#Algus
#Küsi kasutajalt eesnimi
#Salvesta väärtus muutujasse first_name
#Väljastab tervitust "Hello, eesnimi>"
#Lõpp


first_name =input("Enter your first name")
print("Hello, " + first_name + "!")

#f-string
print("Hello, {first_name}!")

#tehke nii, et programm küsiks kasutajalt mitte eesnime, vaid ka perekonnanime ning tervitaks teda nime ja perekonnanimega.
last_name = input("Enter your last name: ")
first_name = input("Sisesta oma eesnimi: ")
last_name = input("Sisesta oma perekonnanimi: ")

print(f"Tere, {first_name} {last_name}!")
