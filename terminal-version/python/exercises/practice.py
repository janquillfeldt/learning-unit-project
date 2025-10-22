#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python Lerneinheit - Übungsaufgaben
Von absolute Grundlagen bis mittelschwer

Jede Funktion ist eine Übung. Führen Sie sie der Reihe nach aus!
"""

import sys
import os

# Hilfsfunktionen für die Übungen
def print_header(title, level="🔷"):
    """Gibt einen schönen Header für jede Übung aus"""
    print("\n" + "="*60)
    print(f"{level} {title}")
    print("="*60)

def print_success(message="Richtig! 🎉"):
    """Erfolgs-Nachricht"""
    print(f"✅ {message}")

def print_hint(hint):
    """Gibt einen Hinweis aus"""
    print(f"💡 Tipp: {hint}")

def print_error(error):
    """Gibt eine Fehlermeldung aus"""
    print(f"❌ {error}")

def get_user_input(prompt="Ihre Antwort: "):
    """Sichere Eingabe vom Benutzer"""
    try:
        return input(prompt)
    except KeyboardInterrupt:
        print("\n👋 Auf Wiedersehen!")
        sys.exit(0)

# =============================================================================
# LEVEL 1: ABSOLUTE GRUNDLAGEN (Keine Vorkenntnisse erforderlich)
# =============================================================================

def aufgabe_1_1_erste_variable():
    """
    Übung 1.1: Ihre erste Variable
    Schwierigkeit: ⭐
    """
    print_header("Übung 1.1: Ihre erste Variable", "⭐")
    
    print("""
📝 PROGRAMMIERAUFGABE:
Schreiben Sie ein Python-Programm, das:
1. Eine Variable 'mein_name' erstellt und Ihren Namen speichert
2. Eine Variable 'mein_alter' erstellt und Ihr Alter speichert  
3. Beide Werte in einem Satz ausgibt

💡 Beispiel:
   mein_name = "Anna"
   mein_alter = 25
   print("Hallo, ich bin " + mein_name + " und " + str(mein_alter) + " Jahre alt!")

🎯 Ihre Aufgabe:
""")
    
    print("Schreiben Sie Ihren Code hier (eine Zeile nach der anderen):")
    print("Drücken Sie einfach Enter bei einer leeren Zeile um zu beenden.")
    print("-" * 50)
    
    # Code sammeln
    user_code = []
    line_number = 1
    
    while True:
        try:
            line = input(f"{line_number:2d}: ")
            if line.strip() == "":
                break
            user_code.append(line)
            line_number += 1
        except KeyboardInterrupt:
            return False
    
    if not user_code:
        print_error("Sie haben keinen Code eingegeben!")
        return False
    
    print("\n� Ihr Code:")
    for i, line in enumerate(user_code, 1):
        print(f"{i:2d}: {line}")
    
    print("\n🚀 Führe Ihren Code aus...")
    try:
        # Code ausführen
        code_string = "\n".join(user_code)
        exec(code_string)
        
        # Prüfen ob Variablen erstellt wurden
        local_vars = {}
        exec(code_string, {}, local_vars)
        
        success = True
        if 'mein_name' not in local_vars:
            print_error("Variable 'mein_name' nicht gefunden!")
            success = False
        if 'mein_alter' not in local_vars:
            print_error("Variable 'mein_alter' nicht gefunden!")
            success = False
            
        if success:
            print_success("Perfekt! Ihr Code funktioniert!")
            print("✅ Variablen erstellt und ausgegeben!")
            return True
        else:
            print_hint("Stellen Sie sicher, dass Sie beide Variablen erstellen: mein_name und mein_alter")
            return False
            
    except Exception as e:
        print_error(f"Fehler in Ihrem Code: {e}")
        print_hint("Überprüfen Sie Syntax, Anführungszeichen und Variablennamen")
        return False

def aufgabe_1_2_zahlen_rechnen():
    """
    Übung 1.2: Mit Zahlen rechnen
    Schwierigkeit: ⭐
    """
    print_header("Übung 1.2: Mit Zahlen rechnen", "⭐")
    
    print("""
📝 PROGRAMMIERAUFGABE:
Schreiben Sie ein Programm für einen einfachen Taschenrechner:

1. Erstellen Sie zwei Variablen: zahl1 = 15, zahl2 = 7
2. Berechnen Sie und geben Sie aus:
   - Addition (zahl1 + zahl2)
   - Subtraktion (zahl1 - zahl2)  
   - Multiplikation (zahl1 * zahl2)
   - Division (zahl1 / zahl2)

💡 Tipp: print("15 + 7 =", zahl1 + zahl2)

🎯 Schreiben Sie Ihren Code:
""")
    
    print("Eine Zeile nach der anderen (Enter bei leerer Zeile = fertig):")
    print("-" * 50)
    
    # Code sammeln
    user_code = []
    line_number = 1
    
    while True:
        try:
            line = input(f"{line_number:2d}: ")
            if line.strip() == "":
                break
            user_code.append(line)
            line_number += 1
        except KeyboardInterrupt:
            return False
    
    if not user_code:
        print_error("Sie haben keinen Code eingegeben!")
        return False
    
    print("\n🔍 Ihr Code:")
    for i, line in enumerate(user_code, 1):
        print(f"{i:2d}: {line}")
    
    print("\n🚀 Führe Ihren Code aus...")
    try:
        # Code ausführen und Output erfassen
        import io
        import sys
        from contextlib import redirect_stdout
        
        output = io.StringIO()
        code_string = "\n".join(user_code)
        
        with redirect_stdout(output):
            exec(code_string)
        
        result = output.getvalue()
        print("📤 Ausgabe Ihres Programms:")
        print(result)
        
        # Einfache Validierung
        if "22" in result and "8" in result and "105" in result:
            print_success("Exzellent! Alle Rechnungen korrekt!")
            print("✅ Addition, Subtraktion, Multiplikation und Division erfolgreich!")
            return True
        else:
            print_hint("Überprüfen Sie, ob Sie alle vier Rechenarten (+ - * /) verwenden")
            print("💡 Erwartete Ergebnisse: 22, 8, 105, 2.142857...")
            return False
            
    except Exception as e:
        print_error(f"Fehler in Ihrem Code: {e}")
        print_hint("Überprüfen Sie Variablennamen und Syntax")
        return False

def aufgabe_1_3_input_verwenden():
    """
    Übung 1.3: Eingaben vom Benutzer
    Schwierigkeit: ⭐
    """
    print_header("Übung 1.3: Eingaben vom Benutzer", "⭐")
    
    print("""
📝 PROGRAMMIERAUFGABE:
Erstellen Sie ein Programm, das den Benutzer nach Informationen fragt:

Ihr Programm soll:
1. Nach dem Namen fragen: input("Wie heißen Sie? ")
2. Nach dem Alter fragen: input("Wie alt sind Sie? ")
3. Das Alter in eine Zahl umwandeln: int(...)
4. Eine personalisierte Nachricht ausgeben

💡 Beispiel:
   name = input("Wie heißen Sie? ")
   alter_text = input("Wie alt sind Sie? ")
   alter = int(alter_text)
   print("Hallo", name, "Sie sind", alter, "Jahre alt!")

🎯 Schreiben Sie Ihr Programm:
""")
    
    print("Code eingeben (Enter bei leerer Zeile = fertig):")
    print("-" * 50)
    
    # Code sammeln
    user_code = []
    line_number = 1
    
    while True:
        try:
            line = input(f"{line_number:2d}: ")
            if line.strip() == "":
                break
            user_code.append(line)
            line_number += 1
        except KeyboardInterrupt:
            return False
    
    if not user_code:
        print_error("Sie haben keinen Code eingegeben!")
        return False
    
    print("\n🔍 Ihr Code:")
    for i, line in enumerate(user_code, 1):
        print(f"{i:2d}: {line}")
    
    print("\n🚀 Ihr Programm wird jetzt ausgeführt...")
    print("💡 Geben Sie Testdaten ein, wenn Ihr Programm nach Input fragt:")
    print("-" * 50)
    
    try:
        code_string = "\n".join(user_code)
        exec(code_string)
        
        # Erfolg prüfen - wenn Code ohne Fehler lief
        success = True
        code_lower = code_string.lower()
        
        if "input(" not in code_lower:
            print_error("Ihr Code verwendet kein input()!")
            success = False
        if "int(" not in code_lower:
            print_hint("Verwenden Sie int() um Text in Zahlen umzuwandeln")
            success = False
        if "print(" not in code_lower:
            print_error("Ihr Code gibt nichts aus mit print()!")
            success = False
            
        if success:
            print_success("Hervorragend! Ihr Programm funktioniert!")
            print("✅ Input erfasst, umgewandelt und ausgegeben!")
            return True
        else:
            return False
            
    except Exception as e:
        print_error(f"Fehler in Ihrem Code: {e}")
        print_hint("Häufige Fehler: Vergessene Anführungszeichen, int() vergessen")
        return False
        print(f"Nächstes Jahr werden Sie {alter + 1} Jahre alt sein.")
        print_success()
    except ValueError:
        print_error("Das war keine gültige Zahl für das Alter!")

def aufgabe_1_4_strings_manipulieren():
    """
    Übung 1.4: Mit Texten arbeiten
    Schwierigkeit: ⭐
    """
    print_header("Übung 1.4: Mit Texten arbeiten", "⭐")
    
    print("""
📝 PROGRAMMIERAUFGABE:
Erstellen Sie ein Programm für Namensverarbeitung:

Ihr Programm soll:
1. Nach Vorname und Nachname fragen
2. Den vollständigen Namen erstellen (Vorname + " " + Nachname)
3. Den Namen in GROSSBUCHSTABEN ausgeben
4. Den Namen in kleinbuchstaben ausgeben  
5. Die Anzahl der Buchstaben zählen (mit len())

💡 Nützliche Befehle:
   text.upper()    # GROSSBUCHSTABEN
   text.lower()    # kleinbuchstaben
   len(text)       # Anzahl Zeichen

🎯 Schreiben Sie Ihr Programm:
""")
    
    print("Code eingeben (Enter bei leerer Zeile = fertig):")
    print("-" * 50)
    
    # Code sammeln
    user_code = []
    line_number = 1
    
    while True:
        try:
            line = input(f"{line_number:2d}: ")
            if line.strip() == "":
                break
            user_code.append(line)
            line_number += 1
        except KeyboardInterrupt:
            return False
    
    if not user_code:
        print_error("Sie haben keinen Code eingegeben!")
        return False
    
    print("\n🔍 Ihr Code:")
    for i, line in enumerate(user_code, 1):
        print(f"{i:2d}: {line}")
    
    print("\n🚀 Ihr Programm wird ausgeführt...")
    print("-" * 50)
    
    try:
        code_string = "\n".join(user_code)
        exec(code_string)
        
        # Erfolg prüfen
        success = True
        code_lower = code_string.lower()
        
        fehler = []
        if "input(" not in code_lower:
            fehler.append("Verwenden Sie input() zum Eingaben sammeln")
        if ".upper()" not in code_lower:
            fehler.append("Verwenden Sie .upper() für Großbuchstaben")
        if ".lower()" not in code_lower:
            fehler.append("Verwenden Sie .lower() für Kleinbuchstaben")
        if "len(" not in code_lower:
            fehler.append("Verwenden Sie len() zum Zählen der Zeichen")
            
        if fehler:
            for f in fehler:
                print_hint(f)
            return False
        else:
            print_success("Ausgezeichnet! Alle String-Operationen verwendet!")
            print("✅ Input, Konkatenation, upper(), lower(), len() - alles dabei!")
            return True
            
    except Exception as e:
        print_error(f"Fehler in Ihrem Code: {e}")
        print_hint("Überprüfen Sie Anführungszeichen und Variablennamen")
        return False

# =============================================================================
# LEVEL 2: KONTROLLSTRUKTUREN (Grundlagen sollten bekannt sein)
# =============================================================================

def aufgabe_2_1_if_else():
    """
    Übung 2.1: Entscheidungen treffen mit if-else
    Schwierigkeit: ⭐⭐
    """
    print_header("Übung 2.1: Entscheidungen treffen", "⭐⭐")
    
    print("""
📝 Aufgabe:
Schreiben Sie ein Programm, das das Alter prüft und entscheidet:
- Unter 13: "Du bist ein Kind"
- 13-17: "Du bist ein Teenager"  
- 18-64: "Du bist erwachsen"
- 65+: "Du bist ein Senior"

💡 Hilfe:
if alter < 13:
    print("Du bist ein Kind")
elif alter < 18:
    print("Du bist ein Teenager")
    """)
    
    try:
        alter = int(input("Wie alt sind Sie? "))
        
        if alter < 0:
            print("Das ist kein gültiges Alter!")
        elif alter < 13:
            print("Du bist ein Kind 🧒")
        elif alter < 18:
            print("Du bist ein Teenager 🧑‍🎓")
        elif alter < 65:
            print("Du bist erwachsen 👨‍💼")
        else:
            print("Du bist ein Senior 👴")
            
        print_success()
    except ValueError:
        print_error("Bitte geben Sie eine gültige Zahl ein!")

def aufgabe_2_2_for_schleife():
    """
    Übung 2.2: Wiederholungen mit for-Schleifen
    Schwierigkeit: ⭐⭐
    """
    print_header("Übung 2.2: For-Schleifen", "⭐⭐")
    
    print("""
📝 Aufgabe:
1. Zählen Sie von 1 bis 10
2. Geben Sie alle geraden Zahlen von 2 bis 20 aus
3. Berechnen Sie die Summe der Zahlen 1 bis 100

💡 Hilfe:
for i in range(1, 11):  # 1 bis 10
    print(i)
    """)
    
    print("1. Zählen von 1 bis 10:")
    for i in range(1, 11):
        print(i, end=" ")
    print()
    
    print("\n2. Gerade Zahlen von 2 bis 20:")
    for i in range(2, 21, 2):  # Start bei 2, Ende bei 20, Schritt 2
        print(i, end=" ")
    print()
    
    print("\n3. Summe von 1 bis 100:")
    summe = 0
    for i in range(1, 101):
        summe += i
    print(f"Die Summe ist: {summe}")
    
    # Zusatz: Benutzer kann eigene Zahl eingeben
    try:
        zahl = int(input("\nBis zu welcher Zahl soll ich die Summe berechnen? "))
        benutzer_summe = sum(range(1, zahl + 1))
        print(f"Summe von 1 bis {zahl}: {benutzer_summe}")
        print_success()
    except ValueError:
        print_error("Das war keine gültige Zahl!")

def aufgabe_2_3_listen():
    """
    Übung 2.3: Listen verstehen und verwenden
    Schwierigkeit: ⭐⭐
    """
    print_header("Übung 2.3: Listen", "⭐⭐")
    
    print("""
📝 Aufgabe:
Arbeiten Sie mit Listen:
1. Erstellen Sie eine Einkaufsliste
2. Fügen Sie Artikel hinzu
3. Entfernen Sie Artikel
4. Prüfen Sie, ob etwas in der Liste ist

💡 Hilfe:
liste = ["Apfel", "Banane"]
liste.append("Orange")  # hinzufügen
liste.remove("Banane")  # entfernen
"Apfel" in liste        # prüfen -> True/False
    """)
    
    # Einkaufsliste Demo
    einkaufsliste = ["Brot", "Milch", "Eier"]
    print(f"Ursprüngliche Liste: {einkaufsliste}")
    
    # Hinzufügen
    einkaufsliste.append("Käse")
    einkaufsliste.append("Butter")
    print(f"Nach dem Hinzufügen: {einkaufsliste}")
    
    # Entfernen
    einkaufsliste.remove("Milch")
    print(f"Nach dem Entfernen von Milch: {einkaufsliste}")
    
    # Prüfen
    artikel = input("\nWelchen Artikel soll ich in der Liste suchen? ")
    if artikel in einkaufsliste:
        print(f"✅ {artikel} ist in der Liste!")
    else:
        print(f"❌ {artikel} ist nicht in der Liste.")
        antwort = input(f"Soll ich {artikel} hinzufügen? (ja/nein): ")
        if antwort.lower() in ['ja', 'j', 'yes', 'y']:
            einkaufsliste.append(artikel)
            print(f"✅ {artikel} wurde hinzugefügt!")
    
    print(f"Finale Liste: {einkaufsliste}")
    print(f"Anzahl Artikel: {len(einkaufsliste)}")
    print_success()

def aufgabe_2_4_while_schleife():
    """
    Übung 2.4: While-Schleifen für Wiederholungen
    Schwierigkeit: ⭐⭐
    """
    print_header("Übung 2.4: While-Schleifen", "⭐⭐")
    
    print("""
📝 Aufgabe:
Erstellen Sie ein einfaches Zahlenratespiel:
- Computer "denkt" sich eine Zahl zwischen 1 und 10
- Benutzer rät, bis er richtig liegt
- Geben Sie Hinweise: "zu hoch" oder "zu niedrig"

💡 Hilfe:
import random
geheimzahl = random.randint(1, 10)
while True:
    # Code hier
    if bedingung:
        break  # Schleife beenden
    """)
    
    import random
    
    geheimzahl = random.randint(1, 10)
    versuche = 0
    max_versuche = 5
    
    print(f"🎯 Ich denke mir eine Zahl zwischen 1 und 10. Sie haben {max_versuche} Versuche!")
    
    while versuche < max_versuche:
        try:
            tipp = int(input(f"Versuch {versuche + 1}: Ihre Zahl? "))
            versuche += 1
            
            if tipp == geheimzahl:
                print(f"🎉 Richtig! Die Zahl war {geheimzahl}!")
                print(f"Sie haben {versuche} Versuche gebraucht.")
                print_success("Zahlenraten gemeistert!")
                break
            elif tipp < geheimzahl:
                print("📈 Zu niedrig!")
            else:
                print("📉 Zu hoch!")
                
            if versuche < max_versuche:
                print(f"Noch {max_versuche - versuche} Versuche übrig.")
                
        except ValueError:
            print_error("Bitte geben Sie eine gültige Zahl ein!")
            
    else:
        print(f"💔 Leider nicht geschafft! Die Zahl war {geheimzahl}.")
        print("Aber das ist okay - Übung macht den Meister! 💪")

# =============================================================================
# LEVEL 3: FUNKTIONEN & FORTGESCHRITTENES (Mittelschwer)
# =============================================================================

def aufgabe_3_1_funktionen_schreiben():
    """
    Übung 3.1: Eigene Funktionen erstellen
    Schwierigkeit: ⭐⭐⭐
    """
    print_header("Übung 3.1: Funktionen schreiben", "⭐⭐⭐")
    
    print("""
📝 Aufgabe:
Schreiben Sie nützliche Funktionen:
1. Eine Funktion, die prüft, ob eine Zahl gerade ist
2. Eine Funktion, die das Minimum von drei Zahlen findet
3. Eine Funktion, die einen Text "schön" formatiert

💡 Hilfe:
def ist_gerade(zahl):
    return zahl % 2 == 0

def minimum_von_drei(a, b, c):
    return min(a, b, c)
    """)
    
    # Demonstration der Funktionen
    def ist_gerade(zahl):
        """Prüft, ob eine Zahl gerade ist"""
        return zahl % 2 == 0
    
    def minimum_von_drei(a, b, c):
        """Findet das Minimum von drei Zahlen"""
        return min(a, b, c)
    
    def text_formatieren(text, stil="normal"):
        """Formatiert Text in verschiedenen Stilen"""
        if stil == "titel":
            return f"{'='*len(text)}\n{text.upper()}\n{'='*len(text)}"
        elif stil == "rahmen":
            rahmen = "*" * (len(text) + 4)
            return f"{rahmen}\n* {text} *\n{rahmen}"
        else:
            return text
    
    # Tests der Funktionen
    print("🧪 Test der Funktionen:")
    
    test_zahlen = [4, 7, 15, 22]
    print("\nGerade/Ungerade Test:")
    for zahl in test_zahlen:
        gerade = ist_gerade(zahl)
        print(f"{zahl} ist {'gerade' if gerade else 'ungerade'}")
    
    print(f"\nMinimum von 15, 7, 23: {minimum_von_drei(15, 7, 23)}")
    
    print("\nText-Formatierung:")
    beispiel_text = "Python macht Spaß"
    print("Normal:", text_formatieren(beispiel_text))
    print("Titel:\n" + text_formatieren(beispiel_text, "titel"))
    print("Rahmen:\n" + text_formatieren(beispiel_text, "rahmen"))
    
    # Interaktive Aufgabe
    try:
        benutzer_zahl = int(input("\nGeben Sie eine Zahl ein, ich prüfe ob sie gerade ist: "))
        if ist_gerade(benutzer_zahl):
            print(f"✅ {benutzer_zahl} ist gerade!")
        else:
            print(f"✅ {benutzer_zahl} ist ungerade!")
        print_success()
    except ValueError:
        print_error("Das war keine gültige Zahl!")

def aufgabe_3_2_dictionaries():
    """
    Übung 3.2: Dictionaries für strukturierte Daten
    Schwierigkeit: ⭐⭐⭐
    """
    print_header("Übung 3.2: Dictionaries", "⭐⭐⭐")
    
    print("""
📝 Aufgabe:
Erstellen Sie ein einfaches Adressbuch mit Dictionaries:
- Speichern Sie Namen, Telefonnummern und E-Mail-Adressen
- Implementieren Sie Suche nach Namen
- Zeigen Sie alle Kontakte an

💡 Hilfe:
person = {
    "name": "Max Mustermann",
    "telefon": "123-456-789",
    "email": "max@example.com"
}
adressbuch = [person1, person2, ...]
    """)
    
    # Beispiel-Adressbuch
    adressbuch = [
        {
            "name": "Anna Schmidt",
            "telefon": "0123-456789",
            "email": "anna.schmidt@email.com",
            "stadt": "Berlin"
        },
        {
            "name": "Max Müller", 
            "telefon": "0987-654321",
            "email": "max.mueller@email.com",
            "stadt": "München"
        },
        {
            "name": "Lisa Weber",
            "telefon": "0555-123456", 
            "email": "lisa.weber@email.com",
            "stadt": "Hamburg"
        }
    ]
    
    def kontakt_anzeigen(person):
        """Zeigt einen Kontakt schön formatiert an"""
        print(f"📞 {person['name']}")
        print(f"   Tel: {person['telefon']}")
        print(f"   📧 {person['email']}")
        print(f"   🏠 {person['stadt']}")
        print("-" * 30)
    
    def alle_kontakte_anzeigen():
        """Zeigt alle Kontakte an"""
        print("📋 Alle Kontakte:")
        for i, person in enumerate(adressbuch, 1):
            print(f"\n{i}. {person['name']}")
            kontakt_anzeigen(person)
    
    def kontakt_suchen(suchname):
        """Sucht nach einem Kontakt"""
        gefunden = []
        for person in adressbuch:
            if suchname.lower() in person['name'].lower():
                gefunden.append(person)
        return gefunden
    
    # Demonstration
    print("🔍 Adressbuch-Demo:")
    alle_kontakte_anzeigen()
    
    # Interaktive Suche
    suchbegriff = input("\nNach welchem Namen möchten Sie suchen? ")
    ergebnisse = kontakt_suchen(suchbegriff)
    
    if ergebnisse:
        print(f"\n✅ {len(ergebnisse)} Kontakt(e) gefunden:")
        for person in ergebnisse:
            kontakt_anzeigen(person)
    else:
        print(f"❌ Kein Kontakt mit '{suchbegriff}' gefunden.")
        
        # Neuen Kontakt hinzufügen?
        antwort = input("Möchten Sie einen neuen Kontakt hinzufügen? (ja/nein): ")
        if antwort.lower() in ['ja', 'j', 'yes', 'y']:
            neuer_kontakt = {}
            neuer_kontakt['name'] = input("Name: ")
            neuer_kontakt['telefon'] = input("Telefon: ")
            neuer_kontakt['email'] = input("E-Mail: ")
            neuer_kontakt['stadt'] = input("Stadt: ")
            
            adressbuch.append(neuer_kontakt)
            print("✅ Kontakt hinzugefügt!")
            kontakt_anzeigen(neuer_kontakt)
    
    print_success("Dictionary-Skills erweitert!")

def aufgabe_3_3_datei_handling():
    """
    Übung 3.3: Mit Dateien arbeiten
    Schwierigkeit: ⭐⭐⭐
    """
    print_header("Übung 3.3: Datei-Handling", "⭐⭐⭐")
    
    print("""
📝 Aufgabe:
Arbeiten Sie mit Dateien:
1. Schreiben Sie Text in eine Datei
2. Lesen Sie den Inhalt einer Datei
3. Hängen Sie Text an eine bestehende Datei an
4. Fehlerbehandlung bei fehlenden Dateien

💡 Hilfe:
with open("datei.txt", "w") as file:  # Schreiben
    file.write("Hallo Welt")

with open("datei.txt", "r") as file:  # Lesen
    inhalt = file.read()
    """)
    
    import os
    
    # Arbeitsverzeichnis für Übungsdateien
    übungsordner = "/home/janq/Git/learning-unit-project/src/assets/data"
    if not os.path.exists(übungsordner):
        os.makedirs(übungsordner)
    
    dateiname = os.path.join(übungsordner, "python_übung.txt")
    
    # 1. Datei schreiben
    print("📝 1. Text in Datei schreiben:")
    benutzer_text = input("Was soll in die Datei geschrieben werden? ")
    
    try:
        with open(dateiname, "w", encoding="utf-8") as file:
            file.write(f"Geschrieben am: {__import__('datetime').datetime.now()}\n")
            file.write(f"Benutzer-Text: {benutzer_text}\n")
            file.write("Diese Datei wurde mit Python erstellt! 🐍\n")
        
        print(f"✅ Text erfolgreich in '{dateiname}' geschrieben!")
        
        # 2. Datei lesen
        print("\n📖 2. Datei-Inhalt lesen:")
        with open(dateiname, "r", encoding="utf-8") as file:
            inhalt = file.read()
            print("Datei-Inhalt:")
            print("-" * 40)
            print(inhalt)
            print("-" * 40)
        
        # 3. Text anhängen
        print("\n➕ 3. Text anhängen:")
        zusatz_text = input("Was soll angehängt werden? ")
        
        with open(dateiname, "a", encoding="utf-8") as file:
            file.write(f"Angehängt: {zusatz_text}\n")
        
        print("✅ Text angehängt!")
        
        # 4. Datei erneut lesen
        print("\n📖 Vollständiger Datei-Inhalt:")
        with open(dateiname, "r", encoding="utf-8") as file:
            zeilen = file.readlines()
            for i, zeile in enumerate(zeilen, 1):
                print(f"{i:2}: {zeile.rstrip()}")
        
        print_success("Datei-Handling gemeistert!")
        
    except FileNotFoundError:
        print_error("Datei nicht gefunden!")
    except PermissionError:
        print_error("Keine Berechtigung zum Schreiben in diese Datei!")
    except Exception as e:
        print_error(f"Ein unerwarteter Fehler ist aufgetreten: {e}")

def aufgabe_3_4_error_handling():
    """
    Übung 3.4: Fehlerbehandlung mit try-except
    Schwierigkeit: ⭐⭐⭐
    """
    print_header("Übung 3.4: Fehlerbehandlung", "⭐⭐⭐")
    
    print("""
📝 Aufgabe:
Schreiben Sie robusten Code mit Fehlerbehandlung:
1. Division durch Null abfangen
2. Ungültige Eingaben behandeln
3. Index-Fehler bei Listen vermeiden
4. Eigene Fehlermeldungen erstellen

💡 Hilfe:
try:
    # Code der Fehler verursachen könnte
except ZeroDivisionError:
    print("Durch Null teilen ist nicht erlaubt!")
except ValueError:
    print("Ungültige Eingabe!")
    """)
    
    def sichere_division():
        """Demonstriert sichere Division mit Fehlerbehandlung"""
        while True:
            try:
                zahl1 = float(input("Erste Zahl: "))
                zahl2 = float(input("Zweite Zahl: "))
                
                if zahl2 == 0:
                    raise ZeroDivisionError("Division durch Null ist nicht erlaubt!")
                
                ergebnis = zahl1 / zahl2
                print(f"✅ {zahl1} ÷ {zahl2} = {ergebnis:.2f}")
                break
                
            except ValueError:
                print_error("Bitte geben Sie gültige Zahlen ein!")
            except ZeroDivisionError as e:
                print_error(str(e))
            except Exception as e:
                print_error(f"Unerwarteter Fehler: {e}")
    
    def sichere_listenabfrage():
        """Demonstriert sicheren Zugriff auf Listen-Elemente"""
        farben = ["rot", "grün", "blau", "gelb", "orange"]
        print(f"Verfügbare Farben: {farben}")
        print(f"Indizes: 0 bis {len(farben)-1}")
        
        while True:
            try:
                index = int(input("Welchen Index möchten Sie abfragen? (-1 zum Beenden): "))
                
                if index == -1:
                    break
                
                if index < 0:
                    # Negative Indizes sind in Python erlaubt, aber wir behandeln sie hier als Fehler
                    print(f"✅ Rückwärts-Index {index}: {farben[index]}")
                else:
                    farbe = farben[index]
                    print(f"✅ Index {index}: {farbe}")
                
            except ValueError:
                print_error("Bitte geben Sie eine gültige Zahl ein!")
            except IndexError:
                print_error(f"Index außerhalb des Bereichs! Gültig: 0 bis {len(farben)-1}")
            except Exception as e:
                print_error(f"Unerwarteter Fehler: {e}")
    
    # Demonstrationen
    print("🧮 1. Sichere Division:")
    sichere_division()
    
    print("\n📋 2. Sichere Listen-Abfrage:")
    sichere_listenabfrage()
    
    # Bonus: Eigene Exception
    class AlterFehler(Exception):
        """Eigene Exception für ungültiges Alter"""
        pass
    
    def alter_validieren():
        """Demonstriert eigene Exceptions"""
        try:
            alter = int(input("\nWie alt sind Sie? "))
            
            if alter < 0:
                raise AlterFehler("Alter kann nicht negativ sein!")
            elif alter > 150:
                raise AlterFehler("Das ist ein sehr hohes Alter!")
            elif alter < 13:
                print("👶 Sie sind sehr jung!")
            else:
                print(f"✅ Ihr Alter ({alter}) ist in Ordnung.")
                
        except ValueError:
            print_error("Bitte geben Sie eine gültige Zahl ein!")
        except AlterFehler as e:
            print_error(f"Alter-Fehler: {e}")
    
    print("\n🎂 3. Alter-Validierung mit eigener Exception:")
    alter_validieren()
    
    print_success("Fehlerbehandlung erfolgreich implementiert!")

# =============================================================================
# HAUPT-MENÜ UND PROGRAMMSTEUERUNG
# =============================================================================

def zeige_menü():
    """Zeigt das Haupt-Menü mit allen verfügbaren Übungen"""
    print("\n" + "="*80)
    print("🐍 PYTHON LERNEINHEIT - ÜBUNGSMENÜ")
    print("="*80)
    
    übungen = [
        # Level 1
        ("1.1", "Erste Variable", "⭐", aufgabe_1_1_erste_variable),
        ("1.2", "Zahlen rechnen", "⭐", aufgabe_1_2_zahlen_rechnen),
        ("1.3", "Input verwenden", "⭐", aufgabe_1_3_input_verwenden),
        ("1.4", "Strings manipulieren", "⭐", aufgabe_1_4_strings_manipulieren),
        
        # Level 2
        ("2.1", "If-else Bedingungen", "⭐⭐", aufgabe_2_1_if_else),
        ("2.2", "For-Schleifen", "⭐⭐", aufgabe_2_2_for_schleife),
        ("2.3", "Listen", "⭐⭐", aufgabe_2_3_listen),
        ("2.4", "While-Schleifen", "⭐⭐", aufgabe_2_4_while_schleife),
        
        # Level 3  
        ("3.1", "Funktionen schreiben", "⭐⭐⭐", aufgabe_3_1_funktionen_schreiben),
        ("3.2", "Dictionaries", "⭐⭐⭐", aufgabe_3_2_dictionaries),
        ("3.3", "Datei-Handling", "⭐⭐⭐", aufgabe_3_3_datei_handling),
        ("3.4", "Error-Handling", "⭐⭐⭐", aufgabe_3_4_error_handling),
    ]
    
    print("\n📚 VERFÜGBARE ÜBUNGEN:")
    print("\n🟢 LEVEL 1 - Absolute Grundlagen (Keine Vorkenntnisse)")
    for nummer, titel, schwierigkeit, _ in übungen[:4]:
        print(f"  {nummer}: {titel} {schwierigkeit}")
    
    print("\n🟡 LEVEL 2 - Kontrollstrukturen (Grundlagen bekannt)")  
    for nummer, titel, schwierigkeit, _ in übungen[4:8]:
        print(f"  {nummer}: {titel} {schwierigkeit}")
        
    print("\n🔴 LEVEL 3 - Funktionen & Fortgeschrittenes (Mittelschwer)")
    for nummer, titel, schwierigkeit, _ in übungen[8:]:
        print(f"  {nummer}: {titel} {schwierigkeit}")
    
    print("\n" + "="*80)
    print("💡 Tipp: Arbeiten Sie die Übungen der Reihe nach durch!")
    print("🔄 Geben Sie 'alle' ein, um alle Übungen nacheinander zu machen")
    print("❌ Geben Sie 'q' ein zum Beenden")
    print("="*80)
    
    return übungen

def main():
    """Hauptprogramm - Menü und Übungsauswahl"""
    print("🎉 Willkommen zur Python Lerneinheit!")
    print("Von absoluten Grundlagen bis zu praktischen Anwendungen")
    
    # Fortschrittsverfolgung
    erfolgreich_absolviert = []
    
    übungen = zeige_menü()
    
    while True:
        try:
            # Fortschritt anzeigen
            if erfolgreich_absolviert:
                print(f"\n✅ Erfolgreich absolviert: {', '.join(erfolgreich_absolviert)}")
            
            auswahl = input("\nWelche Übung möchten Sie machen? (z.B. 1.1, alle, q): ").strip().lower()
            
            if auswahl in ['q', 'quit', 'exit', 'beenden']:
                if erfolgreich_absolviert:
                    print(f"\n🎊 Sie haben {len(erfolgreich_absolviert)} Übungen erfolgreich absolviert!")
                    print("✅ Abgeschlossene Übungen:", ", ".join(erfolgreich_absolviert))
                print("👋 Auf Wiedersehen! Viel Erfolg beim Programmieren!")
                break
            
            elif auswahl == 'alle':
                print("🚀 Alle Übungen werden nacheinander ausgeführt...")
                for nummer, titel, schwierigkeit, funktion in übungen:
                    if nummer not in erfolgreich_absolviert:
                        print(f"\n▶️  Starte Übung {nummer}: {titel}")
                        input("Drücken Sie Enter zum Fortfahren...")
                        erfolg = funktion()
                        if erfolg:
                            erfolgreich_absolviert.append(nummer)
                            print_success(f"Übung {nummer} erfolgreich abgeschlossen!")
                        else:
                            print("🔄 Sie können diese Übung später wiederholen.")
                        input("\nDrücken Sie Enter für die nächste Übung...")
                    else:
                        print(f"✅ Übung {nummer} bereits abgeschlossen!")
                
                if len(erfolgreich_absolviert) == len(übungen):
                    print("🎊 HERZLICHEN GLÜCKWUNSCH! Alle Übungen abgeschlossen!")
                    print("🚀 Sie sind jetzt bereit für echte Python-Projekte!")
                break
            
            elif auswahl == 'menü':
                übungen = zeige_menü()
                continue
            
            else:
                # Suche nach der gewählten Übung
                gefunden = False
                for nummer, titel, schwierigkeit, funktion in übungen:
                    if nummer == auswahl:
                        if nummer in erfolgreich_absolviert:
                            wiederholen = get_user_input(f"✅ Übung {nummer} bereits abgeschlossen. Wiederholen? (j/n): ")
                            if not wiederholen.lower().startswith('j'):
                                continue
                        
                        print(f"\n▶️  Starte Übung {nummer}: {titel} {schwierigkeit}")
                        erfolg = funktion()
                        
                        if erfolg and nummer not in erfolgreich_absolviert:
                            erfolgreich_absolviert.append(nummer)
                            print_success(f"Übung {nummer} erfolgreich abgeschlossen!")
                            
                            # Motivationstext je nach Level
                            if nummer.startswith('1.'):
                                print("🌟 Grundlagen verstanden! Weiter so!")
                            elif nummer.startswith('2.'):
                                print("🚀 Kontrollstrukturen gemeistert! Sie werden besser!")
                            elif nummer.startswith('3.'):
                                print("🏆 Fortgeschrittene Konzepte verstanden! Beeindruckend!")
                        
                        gefunden = True
                        break
                
                if not gefunden:
                    print(f"❌ Übung '{auswahl}' nicht gefunden.")
                    print("💡 Tipp: Geben Sie 'menü' ein, um alle Übungen zu sehen.")
        
        except KeyboardInterrupt:
            print("\n👋 Programm beendet. Auf Wiedersehen!")
            break
        except Exception as e:
            print_error(f"Ein Fehler ist aufgetreten: {e}")

if __name__ == "__main__":
    main()