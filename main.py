from länder import visa_länder_alphabetiskt, länder, Stad

while True:
    print("""
1. Visa länder
2. Välj land
0. Avsluta                 
""")

    val = input("Skriv in ditt val: ")

    if val == "1":
        sorterade_länder = visa_länder_alphabetiskt(länder)
        for land in sorterade_länder:
            print(land)
        input("Tryck any key för att fortsätta...")
    elif val == "2":
        while True:

            visa_länder_alphabetiskt(länder)
            val_av_land = input("Skriv in land som du vill veta mer om: ")
            if val_av_land in länder:
                print("""
    Vad vill du veta mer om:
    1. Huvudstad
    2. Störst area
    3. Störst population
    0. Gå tillbaka 
                            """)
                val2 = input("Ditt val: ")

            if val2 == "1":
                for land, stad in länder.items():
                    if land == val_av_land:    
                        for s in stad:
                            if s.huvudstad:
                                print(s.namn)
            elif val2 == "2":
                störst_area = 0
                for land, stad in länder.items():
                    if land == val_av_land:   
                        for s in stad:
                            if s.area > störst_area:
                                störst_area = s.area
                                land_med_störst_area = s.namn
                print(f"Staden med störst area är: {land_med_störst_area} med area {störst_area}km².")

            elif val2 == "3":
                störst_pop = 0
                for land, stad in länder.items():
                    if land == val_av_land:   
                        for s in stad:
                            if s.population > störst_pop:
                                störst_pop = s.population
                                land_med_störst_pop = s.namn
                print(f"Staden med störst population är: {land_med_störst_pop} med {störst_pop} invånare.")
            elif val2 == "0":
                break
            else:
                print("Du måsta välja 1-3.")
    elif val == "0":
        print("Programmet avslutas.")
        break
    else:
        print("Du måsta skriva 0-3.")