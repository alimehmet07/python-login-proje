vorname =      "Mehmet Ali"
nachname =     "Dagin"
geburstdatum = "15.03.2002"

v_name = input("Name:")
if v_name == vorname:
    n_name = input("Nachname:")
    if n_name == nachname:
        g_datum = input("Geburtsdatum (TT.MM.JJJJ): ")
        if g_datum == geburstdatum:
            print("Alle Angaben sind richtig! ✅")
        else:
            print("Geburstdatum ist falsch!")
    else:
        print("Nachname ist falsch!")   
else:
    print("Vorname ist falsch!")
            
    

