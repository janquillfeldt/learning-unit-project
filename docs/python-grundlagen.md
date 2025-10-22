# 🐍 Python Grundlagen - Komplette Einführung

## 📚 Inhaltsverzeichnis
1. [Was ist Python?](#was-ist-python)
2. [Erste Schritte](#erste-schritte)
3. [Variablen und Datentypen](#variablen-und-datentypen)
4. [Operatoren](#operatoren)
5. [Kontrollstrukturen](#kontrollstrukturen)
6. [Funktionen](#funktionen)
7. [Datenstrukturen](#datenstrukturen)
8. [Fehlerbehandlung](#fehlerbehandlung)
9. [Praktische Beispiele](#praktische-beispiele)

---

## Was ist Python?

Python ist eine **moderne, vielseitige Programmiersprache**, die für ihre einfache Syntax und Lesbarkeit bekannt ist.

### 🌟 Warum Python lernen?

- ✅ **Einfach zu lernen** - Klare, lesbare Syntax
- ✅ **Vielseitig** - Web, Data Science, KI, Automatisierung
- ✅ **Große Community** - Millionen von Entwicklern weltweit
- ✅ **Viele Bibliotheken** - Für fast jede Aufgabe
- ✅ **Gut bezahlt** - Gefragte Fähigkeit auf dem Arbeitsmarkt

### 💼 Einsatzgebiete

- 🌐 **Webentwicklung** - Django, Flask
- 📊 **Data Science** - Pandas, NumPy, Matplotlib
- 🤖 **Machine Learning** - TensorFlow, PyTorch
- 🔧 **Automatisierung** - Skripte, Bots
- 🎮 **Spieleentwicklung** - Pygame
- 📱 **Desktop-Apps** - PyQt, Tkinter

---

## Erste Schritte

### Installation überprüfen

```bash
python3 --version
```

### Ihr erstes Python-Programm

```python
print("Hallo Welt!")
```

**Ausgabe:**
```
Hallo Welt!
```

### Python interaktiv nutzen

```bash
python3
>>> 2 + 2
4
>>> print("Python ist toll!")
Python ist toll!
>>> exit()
```

---

## Variablen und Datentypen

### Was sind Variablen?

Variablen sind **Behälter für Daten**. Sie speichern Werte, die Sie später verwenden können.

### Variablen erstellen

```python
# Variablen zuweisen (kein Datentyp nötig!)
name = "Anna"
alter = 25
groesse = 1.68
ist_student = True
```

### 📦 Grundlegende Datentypen

#### 1️⃣ String (Text)

```python
# Strings mit " oder '
vorname = "Max"
nachname = 'Mustermann'
vollname = vorname + " " + nachname  # Verketten

# String-Methoden
text = "Hallo Welt"
print(text.upper())      # HALLO WELT
print(text.lower())      # hallo welt
print(text.replace("Hallo", "Guten Tag"))  # Guten Tag Welt
print(len(text))         # 10 (Länge)

# F-Strings (modern)
name = "Anna"
alter = 25
print(f"Ich bin {name} und {alter} Jahre alt")
```

#### 2️⃣ Integer (Ganzzahl)

```python
alter = 25
jahr = 2025
negative_zahl = -10

# Rechnen mit Integers
summe = 10 + 5          # 15
differenz = 10 - 5      # 5
produkt = 10 * 5        # 50
quotient = 10 / 5       # 2.0
ganzzahl_division = 10 // 3  # 3
rest = 10 % 3           # 1 (Modulo)
potenz = 2 ** 3         # 8
```

#### 3️⃣ Float (Kommazahl)

```python
pi = 3.14159
temperatur = -5.5
preis = 19.99

# Rundung
zahl = 3.14159
print(round(zahl, 2))   # 3.14
```

#### 4️⃣ Boolean (Wahrheitswert)

```python
ist_student = True
hat_fuehrerschein = False

# Vergleiche ergeben Boolean
print(5 > 3)            # True
print(10 == 10)         # True
print("Hallo" == "hallo")  # False
```

#### 5️⃣ NoneType (Kein Wert)

```python
nichts = None
# Wird verwendet wenn kein Wert vorhanden ist
```

### 🔍 Datentyp prüfen

```python
name = "Anna"
alter = 25

print(type(name))       # <class 'str'>
print(type(alter))      # <class 'int'>
```

### 🔄 Datentyp konvertieren

```python
# String zu Integer
alter_str = "25"
alter_int = int(alter_str)

# Integer zu String
zahl = 42
text = str(zahl)

# String zu Float
preis_str = "19.99"
preis = float(preis_str)

# Praktisches Beispiel
eingabe = input("Wie alt sind Sie? ")  # Gibt immer String zurück
alter = int(eingabe)  # Zu Integer konvertieren
```

---

## Operatoren

### Arithmetische Operatoren

```python
a = 10
b = 3

print(a + b)    # 13  Addition
print(a - b)    # 7   Subtraktion
print(a * b)    # 30  Multiplikation
print(a / b)    # 3.333... Division
print(a // b)   # 3   Ganzzahl-Division
print(a % b)    # 1   Modulo (Rest)
print(a ** b)   # 1000 Potenz
```

### Vergleichsoperatoren

```python
x = 5
y = 10

print(x == y)   # False  Gleich
print(x != y)   # True   Ungleich
print(x > y)    # False  Größer
print(x < y)    # True   Kleiner
print(x >= y)   # False  Größer oder gleich
print(x <= y)   # True   Kleiner oder gleich
```

### Logische Operatoren

```python
# AND - Beide müssen True sein
print(True and True)    # True
print(True and False)   # False

# OR - Mindestens einer muss True sein
print(True or False)    # True
print(False or False)   # False

# NOT - Invertiert den Wert
print(not True)         # False
print(not False)        # True

# Praktisch:
alter = 20
hat_ausweis = True

if alter >= 18 and hat_ausweis:
    print("Einlass gewährt!")
```

### Zuweisungsoperatoren

```python
x = 5       # Einfache Zuweisung

x += 3      # x = x + 3  → x ist jetzt 8
x -= 2      # x = x - 2  → x ist jetzt 6
x *= 4      # x = x * 4  → x ist jetzt 24
x /= 3      # x = x / 3  → x ist jetzt 8.0
```

---

## Kontrollstrukturen

### If-Else Bedingungen

```python
# Einfaches If
alter = 18
if alter >= 18:
    print("Volljährig")

# If-Else
alter = 16
if alter >= 18:
    print("Volljährig")
else:
    print("Minderjährig")

# If-Elif-Else
note = 85

if note >= 90:
    print("Sehr gut!")
elif note >= 75:
    print("Gut!")
elif note >= 60:
    print("Befriedigend")
else:
    print("Durchgefallen")
```

**⚠️ Wichtig: Einrückung in Python**
```python
# RICHTIG:
if True:
    print("Eingerückt!")  # 4 Leerzeichen

# FALSCH:
if True:
print("Nicht eingerückt!")  # SyntaxError!
```

### For-Schleifen

```python
# Über Zahlen iterieren
for i in range(5):
    print(i)  # 0, 1, 2, 3, 4

# Range mit Start und Ende
for i in range(2, 8):
    print(i)  # 2, 3, 4, 5, 6, 7

# Range mit Schritten
for i in range(0, 10, 2):
    print(i)  # 0, 2, 4, 6, 8

# Über Liste iterieren
namen = ["Anna", "Bob", "Charlie"]
for name in namen:
    print(f"Hallo {name}!")

# Mit Index
for index, name in enumerate(namen):
    print(f"{index + 1}. {name}")
```

### While-Schleifen

```python
# Grundlegende While-Schleife
zahl = 1
while zahl <= 5:
    print(zahl)
    zahl += 1  # Wichtig: Zähler erhöhen!

# Mit Break
while True:
    antwort = input("Weiter? (j/n): ")
    if antwort == "n":
        break  # Schleife verlassen
    print("OK, weiter geht's!")

# Mit Continue
for i in range(10):
    if i % 2 == 0:
        continue  # Gerade Zahlen überspringen
    print(i)  # Nur ungerade Zahlen
```

---

## Funktionen

### Was sind Funktionen?

Funktionen sind **wiederverwendbare Code-Blöcke**. Sie nehmen Eingaben (Parameter) und können Ausgaben (return) liefern.

### Einfache Funktion

```python
# Funktion definieren
def begruessen():
    print("Hallo!")

# Funktion aufrufen
begruessen()  # Ausgabe: Hallo!
```

### Funktionen mit Parametern

```python
def begruessen(name):
    print(f"Hallo {name}!")

begruessen("Anna")  # Hallo Anna!
begruessen("Max")   # Hallo Max!

# Mehrere Parameter
def addieren(a, b):
    summe = a + b
    print(f"{a} + {b} = {summe}")

addieren(5, 3)  # 5 + 3 = 8
```

### Return-Werte

```python
def addieren(a, b):
    return a + b

ergebnis = addieren(5, 3)
print(ergebnis)  # 8

# Mehrere Return-Werte
def rechnen(a, b):
    summe = a + b
    differenz = a - b
    return summe, differenz

s, d = rechnen(10, 3)
print(f"Summe: {s}, Differenz: {d}")
```

### Standard-Parameter

```python
def begruessen(name, anrede="Hallo"):
    print(f"{anrede} {name}!")

begruessen("Anna")              # Hallo Anna!
begruessen("Bob", "Guten Tag")  # Guten Tag Bob!
```

### Praktisches Beispiel

```python
def ist_primzahl(zahl):
    """Prüft ob eine Zahl eine Primzahl ist"""
    if zahl < 2:
        return False
    
    for i in range(2, int(zahl ** 0.5) + 1):
        if zahl % i == 0:
            return False
    
    return True

print(ist_primzahl(7))   # True
print(ist_primzahl(10))  # False
```

---

## Datenstrukturen

### Listen (Arrays)

```python
# Liste erstellen
fruechte = ["Apfel", "Banane", "Orange"]
zahlen = [1, 2, 3, 4, 5]
gemischt = [1, "Text", True, 3.14]

# Zugriff auf Elemente
print(fruechte[0])   # Apfel (Index beginnt bei 0!)
print(fruechte[-1])  # Orange (letztes Element)

# Liste verändern
fruechte.append("Mango")       # Am Ende hinzufügen
fruechte.insert(0, "Erdbeere") # An Position einfügen
fruechte.remove("Banane")      # Element entfernen
letztes = fruechte.pop()       # Letztes entfernen und zurückgeben

# Listen-Methoden
zahlen = [3, 1, 4, 1, 5, 9, 2, 6]
zahlen.sort()           # Sortieren
print(zahlen)           # [1, 1, 2, 3, 4, 5, 6, 9]
print(len(zahlen))      # 8 (Länge)
print(zahlen.count(1))  # 2 (wie oft kommt 1 vor?)

# Slicing (Teile der Liste)
zahlen = [0, 1, 2, 3, 4, 5]
print(zahlen[1:4])      # [1, 2, 3]
print(zahlen[:3])       # [0, 1, 2]
print(zahlen[3:])       # [3, 4, 5]
print(zahlen[::2])      # [0, 2, 4] (jeden 2.)
```

### Dictionaries (Wörterbücher)

```python
# Dictionary erstellen
person = {
    "name": "Anna",
    "alter": 25,
    "stadt": "Berlin",
    "beruf": "Entwicklerin"
}

# Zugriff auf Werte
print(person["name"])        # Anna
print(person.get("alter"))   # 25

# Werte ändern
person["alter"] = 26
person["email"] = "anna@example.com"  # Neuen Schlüssel hinzufügen

# Dictionary durchlaufen
for key, value in person.items():
    print(f"{key}: {value}")

# Praktisches Beispiel: Wörterzähler
text = "Hallo Welt Hallo Python"
woerter = text.split()
zaehler = {}

for wort in woerter:
    if wort in zaehler:
        zaehler[wort] += 1
    else:
        zaehler[wort] = 1

print(zaehler)  # {'Hallo': 2, 'Welt': 1, 'Python': 1}
```

### Tupel (unveränderliche Listen)

```python
# Tupel erstellen
koordinaten = (10, 20)
rgb_farbe = (255, 0, 128)

# Zugriff wie bei Listen
x, y = koordinaten
print(x)  # 10

# Tupel sind unveränderbar!
# koordinaten[0] = 15  # TypeError!
```

### Sets (Mengen)

```python
# Set erstellen (nur eindeutige Werte)
zahlen = {1, 2, 3, 3, 4, 5}
print(zahlen)  # {1, 2, 3, 4, 5} (3 nur einmal!)

# Set-Operationen
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a | b)  # {1, 2, 3, 4, 5, 6} Vereinigung
print(a & b)  # {3, 4} Schnittmenge
print(a - b)  # {1, 2} Differenz
```

---

## Fehlerbehandlung

### Try-Except

```python
# Fehler abfangen
try:
    zahl = int(input("Geben Sie eine Zahl ein: "))
    ergebnis = 10 / zahl
    print(f"Ergebnis: {ergebnis}")
except ValueError:
    print("Das war keine gültige Zahl!")
except ZeroDivisionError:
    print("Division durch 0 ist nicht erlaubt!")
except Exception as e:
    print(f"Ein Fehler ist aufgetreten: {e}")
finally:
    print("Dieser Code wird immer ausgeführt")
```

---

## Praktische Beispiele

### Beispiel 1: Taschenrechner

```python
def taschenrechner():
    print("=== Einfacher Taschenrechner ===")
    
    zahl1 = float(input("Erste Zahl: "))
    operator = input("Operator (+, -, *, /): ")
    zahl2 = float(input("Zweite Zahl: "))
    
    if operator == "+":
        print(f"Ergebnis: {zahl1 + zahl2}")
    elif operator == "-":
        print(f"Ergebnis: {zahl1 - zahl2}")
    elif operator == "*":
        print(f"Ergebnis: {zahl1 * zahl2}")
    elif operator == "/":
        if zahl2 != 0:
            print(f"Ergebnis: {zahl1 / zahl2}")
        else:
            print("Division durch 0!")
    else:
        print("Ungültiger Operator!")

taschenrechner()
```

### Beispiel 2: Einkaufsliste

```python
def einkaufsliste():
    liste = []
    
    while True:
        print("\n=== Einkaufsliste ===")
        print("1. Artikel hinzufügen")
        print("2. Liste anzeigen")
        print("3. Artikel entfernen")
        print("4. Beenden")
        
        auswahl = input("Ihre Wahl: ")
        
        if auswahl == "1":
            artikel = input("Artikel: ")
            liste.append(artikel)
            print(f"✓ {artikel} hinzugefügt")
            
        elif auswahl == "2":
            if liste:
                print("\nIhre Einkaufsliste:")
                for i, artikel in enumerate(liste, 1):
                    print(f"{i}. {artikel}")
            else:
                print("Liste ist leer!")
                
        elif auswahl == "3":
            artikel = input("Zu entfernen: ")
            if artikel in liste:
                liste.remove(artikel)
                print(f"✓ {artikel} entfernt")
            else:
                print("Artikel nicht gefunden!")
                
        elif auswahl == "4":
            print("Auf Wiedersehen!")
            break

einkaufsliste()
```

### Beispiel 3: Zahlenraten-Spiel

```python
import random

def zahlenraten():
    print("=== Zahlenraten-Spiel ===")
    geheimzahl = random.randint(1, 100)
    versuche = 0
    
    while True:
        try:
            tipp = int(input("Rate eine Zahl (1-100): "))
            versuche += 1
            
            if tipp < geheimzahl:
                print("Zu niedrig!")
            elif tipp > geheimzahl:
                print("Zu hoch!")
            else:
                print(f"🎉 Richtig! Du hast {versuche} Versuche gebraucht!")
                break
        except ValueError:
            print("Bitte geben Sie eine Zahl ein!")

zahlenraten()
```

---

## 🎯 Nächste Schritte

### Jetzt üben!

1. **Terminal-Version starten:**
   ```bash
   cd terminal-version/python
   python3 exercises/practice.py
   ```

2. **Web-Version nutzen:**
   ```
   http://localhost:5000
   ```

### Weiterführende Themen

- 📦 **Module & Packages** - Code organisieren
- 📁 **File I/O** - Dateien lesen und schreiben
- 🎨 **OOP** - Objektorientierte Programmierung
- 🌐 **Web Scraping** - Daten aus dem Internet
- 📊 **Data Science** - Pandas, NumPy
- 🤖 **APIs nutzen** - Externe Dienste einbinden

### 📚 Ressourcen

- 🌐 [Python.org - Offizielle Dokumentation](https://docs.python.org/3/)
- 📖 [Real Python](https://realpython.com/)
- 🎓 [Python Tutorial (Deutsch)](https://py-tutorial-de.readthedocs.io/)
- 💬 [Python Discord Community](https://discord.gg/python)

---

**Viel Erfolg beim Python-Lernen! 🐍🚀**
