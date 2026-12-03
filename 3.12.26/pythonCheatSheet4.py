# file: pythonCheatSheet4

# November:
# so gehts nicht!
# class NULL(None):
#     pass
# class NULL(NoneType):
#      pass

NULL = None



def main() -> None:
    print("Hello No NULL November!")

    # Tupel:
    # EXKURS INSY: movie-Tabelle: TUPEL (1, 'Titanic', 1997, 'USA')
    einTupel : tuple = (1,"Titanic", 1997, "USA")
    print("Film-Name: ", einTupel[1])
    #einTupel[1] = "Heidi" -> geht nicht
    #einTupel.KEINEMETHODE
    print("Das Tupel:", einTupel)
    # entpacken
    id, titel, jahr, land = einTupel
    print(f"Film mit ID {id} lautet {titel} und wurde \
         {jahr} in  {land} produziert")
    # erzeuge fuer den Film ein Dictionary
    einDictionary : dict = { }

    einDictionary = {
        "key1" : "vlaue1",
        "key2" : 2,
        "key3" : [None, "blabla"]
    }
    # speichere Werte in dem Dict
    einDictionary["id"] = id
    einDictionary["titel"] = titel
    einDictionary["jahr"] = jahr
    einDictionary["land"] = land
    einDictionary["NULL"] = NULL
    print("Unser Dictionary: ", einDictionary)

    # schreibe und lese in dateien
    DATEIPFAD = "eineDatei.txt"

    # instanziere Datei mit None-Datentyp
    datei = NULL
    # versuche die folgenden Operationen
    try:
        datei = open(DATEIPFAD,"r",encoding="utf-8")
        inhalt = datei.readlines()
        print("Dateiinhalt: ",inhalt)

        # werfe eine Ausnahme
        raise Exception("wir haben einen Fehler produziert!!!!")

        # zuletzt immer: datei schliessen
        datei.close()
    except FileNotFoundError as fehler:
        # an dieser stelle wissen wir, dass ein Fehler aufgetreten ist
        # -> also: Fehlerbehandlung
        print("Ein Fehler ist aufgetreten")
        print(fehler)
    except Exception as allgemeinerFehler:
        print("ein allgemeiner Fehler ist aufgetreten")
        print(allgemeinerFehler)

    finally:
        # DIESER CODE WIRD IMMER AUSGEFUEHRT

        # auf jeden Fall: Datei Schliessen
        if datei is not None:
            # nur wenn datei nicht NULL ist
            # haben wir eine offene Verbindung
            # -> daher schliessen
            datei.close()
            print("Datei wurde erfolgreich geschlossen!")
    
    # pruefe Erfolg mit "echo $?"
    # 0 -> return EXIT_SUCCESS; -> Programm war erfolgreich
    # 1 -> return EXIT_FAILURE; -> Programm ist abgestuerzt
    #raise Exception("haha")
    #pass

    # wir wollen in die Datei schreiben
    # wir testen jetzt eine Alternative zu try-except-finally
    # stattdessen nehmen wir with, kuemmert sich um das schliessen der datei
    with open(DATEIPFAD,"a",encoding="utf-8") as datei2:
        # hier kann ich zugriff auf die Datei haben
        datei2.write("Hallo aus dem Python Programm!!!\n")
        datei2.writelines(["Hallo\n","weitere\n","Zeilen!!\n"])
        datei2.write(str(einDictionary))
        datei2.write(str(einTupel))
        pass


    # hier ist die Datei wieder geschlossen
    
#fortsetzung am 2026-12-03
#ziel: schreibe ein dictionary in eine Dateil
#im JSON format

    import json
    einDictionary["bool"] = True
    einJSONString = json.dumps(einDictionary)
    #testweise ausgeben
    print("Dictionary in JSON-Notation:", einJSONString)

    #schreibe den json string in eine datei
    jsonDatei = "JSONDatei.json"

    # Todo: 
    # 1. datei zum schreiben öffnen
    # 2. json string hineinschreiben


    with open(jsonDatei, "w", encoding="utf-8") as datei3:
        datei3.write(einJSONString)

        #lese die selbe datei wieder ein
        #konventiere das json objekt in ein python dictionary

        # 1. oeffnen zum lesen
    with open(jsonDatei, "r", encoding="utf-8") as datei4:
        # 2. datei auslesen
        inhalt = datei4.readline() #gibt nur eine zeile
        # 3. format konventieren

        neuesDictionary = json.loads(inhalt)
        print("gelesener JSON-Inhalt", neuesDictionary)
        if neuesDictionary["bool"]:
            print("Der Boolsche-Wert ist WAHR!")

    #nun sehen wir uns das datenformat csv an
    #csv: comma separated Values

    #importiere neue Bibliothek
    import csv
    csvDatei = "CSVDatei.csv"

    # ToDo : film im CSV-Format speichern
    ueberschriftsZeile = ("id", "titel", "jahr", "land")
    # 1. Datei zum schreiben oeffnen
    with open(csvDatei, "w", encoding="utf-8") as datei5:
        # 2. Format konventieren
        writer = csv.writer(datei5)

        # 3. in Datei schreiben
        writer.writerow(ueberschriftsZeile)
        writer.writerow(einTupel)

        barbie = (2, "Barbie", 2007, "USA-Wyoming")
        writer.writerow(barbie)

    #nun lesen wir die csv-datei wieder aus
    #diesmal konventieren wir die zeilen in Tupel

    with open(csvDatei, "r", encoding="utf-8") as datei6:

        leser = csv.DictReader(datei6)
        for zeile in leser:
            print("Ein Film:", zeile)

if __name__ == "__main__":
    main()