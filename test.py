def controleer_getallen():
    try:
        getal1 = float(input("Voer het eerste getal in: "))
        getal2 = float(input("Voer het tweede getal in: "))

        resultaat = (getal1 == getal2)

        print(resultaat)
        return resultaat
    except ValueError: 
       print("Foutmelding: Voer a.u.b. alleen getallen in.")
       return False 
       
print(f"Return waarde = {controleer_getallen()}")