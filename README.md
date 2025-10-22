# Python, JavaScript & HTML Lerneinheit - Von Null bis Anwendungsbereit

[![Python](https://img.shields.io/badge/Python-3.12%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![JavaScript](https://img.shields.io/badge/JavaScript-ES6%2B-yellow?logo=javascript&logoColor=white)](https://developer.mozilla.org/en-US/docs/Web/JavaScript)
[![HTML/CSS](https://img.shields.io/badge/HTML%2FCSS-5%2F3-orange?logo=html5&logoColor=white)](https://developer.mozilla.org/en-US/docs/Web/HTML)
[![Flask](https://img.shields.io/badge/Flask-2.3%2B-black?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![GitHub Stars](https://img.shields.io/github/stars/janquillfeldt/learning-unit-project?style=social)](https://github.com/janquillfeldt/learning-unit-project)

## 📚 Übersicht
Diese Lerneinheit führt Sie von absoluten Grundlagen bis zu praktischen Anwendungen in **Python, JavaScript** und HTML/CSS. Jede Lektion baut auf der vorherigen auf.

**🎓 Zwei Lernversionen verfügbar:**
- **Terminal-Version**: Klassische Kommandozeilen-Übungen für Python & JavaScript (📁 `terminal-version/`)
- **Web-Version**: Moderne Browser-Oberfläche mit Live-Editor für alle Sprachen (📁 `web-version/`)

**📖 NEU: Umfassende Lernmaterialien!**
- 📘 **[Python Grundlagen](docs/python-grundlagen.md)** - Komplette Einführung mit Beispielen
- 📗 **[JavaScript Grundlagen](docs/javascript-grundlagen.md)** - Von Null zum JavaScript-Entwickler
- 📙 **[HTML & CSS Grundlagen](docs/html-css-grundlagen.md)** - Webdesign von Anfang an
- 📚 **[Lernmaterialien-Übersicht](docs/README.md)** - Lernpfade und Ressourcen

## 🎯 Lernziele
- **Python**: Von ersten Variablen bis zu funktionalen Programmen
- **JavaScript**: Von Grundlagen bis zu modernen Webanwendungen
- **HTML/CSS**: Von einfachen Webseiten bis zu responsiven Layouts
- **Praxis**: Kombinierte Projekte mit allen Technologien

## 🚀 Schnellstart

� **Neu hier?** Lesen Sie zuerst das **[SCHNELLSTART.md](SCHNELLSTART.md)** für eine geführte Einführung!

### Option 1: Grundlagen lernen (EMPFOHLEN für Anfänger)

```bash
# 1. Lesen Sie die Grundlagen-Guides:
docs/python-grundlagen.md      # ~45 Min
docs/javascript-grundlagen.md  # ~45 Min  
docs/html-css-grundlagen.md    # ~50 Min

# 2. Dann starten Sie mit den Übungen!
```

### Option 2: Direkt üben (für Erfahrene)

Siehe [Schnellstart-Optionen](#schnellstart-optionen) weiter unten.

## �📋 Kursstruktur

### 🐍 Python Lernpfad

📖 **[→ Python Grundlagen lesen](docs/python-grundlagen.md)** (45 Min Lesezeit)

#### **Level 1: Absolute Grundlagen** (Keine Vorkenntnisse)
- ✅ Variablen und Datentypen
- ✅ Print und Input
- ✅ Einfache Berechnungen
- ✅ Strings manipulieren

#### **Level 2: Kontrollstrukturen** (Grundlagen bekannt)
- ✅ If-else Bedingungen
- ✅ Schleifen (for, while)
- ✅ Listen und Tupel
- ✅ Einfache Algorithmen

#### **Level 3: Funktionen & Datenstrukturen** (Mittelschwer)
- ✅ Funktionen schreiben
- ✅ Dictionaries verwenden
- ✅ File-Handling
- ✅ Error-Handling

### 🟨 JavaScript Lernpfad

📖 **[→ JavaScript Grundlagen lesen](docs/javascript-grundlagen.md)** (45 Min Lesezeit)

#### **Level 1: Absolute Grundlagen** (Keine Vorkenntnisse)
- ✅ Variablen (let, const)
- ✅ Datentypen und Operatoren
- ✅ Arrays und Funktionen
- ✅ Erste Programme

#### **Level 2: Kontrollstrukturen** (Grundlagen bekannt)
- ✅ If-else und Switch
- ✅ Schleifen (for, while)
- ✅ Objekte
- ✅ DOM-Manipulation

### 🌐 HTML/CSS Lernpfad

📖 **[→ HTML & CSS Grundlagen lesen](docs/html-css-grundlagen.md)** (50 Min Lesezeit)

#### **Level 1: HTML Grundlagen** (Keine Vorkenntnisse)
- ✅ HTML-Struktur verstehen
- ✅ Wichtige Tags (h1-h6, p, a, img)
- ✅ Listen und Tabellen
- ✅ Einfache Formulare

#### **Level 2: CSS Styling** (HTML Grundlagen bekannt)
- ✅ CSS-Selektoren
- ✅ Farben und Schriften
- ✅ Box-Model verstehen
- ✅ Layout-Grundlagen

#### **Level 3: Responsive Design** (Mittelschwer)
- ✅ Flexbox Layout
- ✅ CSS Grid
- ✅ Media Queries
- ✅ Mobile-First Design

## 🚀 Schnellstart-Optionen

### Option 1: Terminal-Version (Einfach, keine Installation)

**Python:**
```bash
cd terminal-version/python
python3 exercises/practice.py
```

**JavaScript:**
```bash
cd terminal-version/javascript
node exercises/practice.js
```

### Option 2: Web-Version (Moderne UI)
```bash
# Voraussetzungen installieren (einmalig)
pip install Flask
sudo apt install nodejs    # Für JavaScript-Unterstützung

# Web-Server starten
cd web-version
python app.py

# Browser öffnen: http://localhost:5000
```

### HTML-Übungen ansehen:
```bash
# Öffnen Sie index.html in Ihrem Browser
cd src/html
# Oder verwenden Sie einen lokalen Server:
python -m http.server 8000
```

## 📁 Projektstruktur

```
learning-unit-project/
│
├── terminal-version/          # Terminal-basierte Lernversion
│   ├── README.md             # Dokumentation für Terminal-Version
│   ├── python/
│   │   ├── main.py           # Python Hauptmenü
│   │   ├── exercises/
│   │   │   └── practice.py   # Python-Übungen (Level 1-3)
│   │   └── utils/
│   │       └── helpers.py    # Python Hilfsfunktionen
│   └── javascript/
│       ├── main.js           # JavaScript Hauptmenü
│       └── exercises/
│           └── practice.js   # JavaScript-Übungen (Level 1-2)
│
├── web-version/              # Web-basierte Lernversion
│   ├── README.md            # Dokumentation für Web-Version
│   ├── app.py               # Flask Web-Server (Python + JavaScript)
│   ├── templates/
│   │   ├── index.html       # Hauptseite mit Tab-Wechsel
│   │   └── exercise.html    # Übungsseite (beide Sprachen)
│   └── static/
│       ├── css/             # Stylesheets
│       └── js/              # JavaScript
│
├── src/                     # Original-Quelldateien
│   ├── html/               # HTML/CSS Lernmaterialien
│   │   ├── index.html      # HTML Hauptseite
│   │   ├── exercises/
│   │   │   └── practice.html
│   │   └── css/
│   │       └── styles.css
│   ├── python/             # Python-Quelldateien
│   └── assets/             # Übungsdaten
│
├── tests/                  # Unit Tests
│   ├── test_python.py
│   └── test_html
│
├── requirements.txt        # Python-Abhängigkeiten
└── README.md              # Diese Datei
```

## 💡 Tipps zum Lernen

1. **Wählen Sie Ihre bevorzugte Version**
   - Terminal-Version: Schnell, einfach, keine Installation
   - Web-Version: Moderne UI, visuelles Feedback, Code-Editor
   
2. **Beginnen Sie mit Level 1** - auch wenn Sie meinen, schon etwas zu wissen

3. **Machen Sie alle Übungen** - Übung macht den Meister

4. **Experimentieren Sie** - ändern Sie den Code und schauen Sie, was passiert

5. **Fehler sind normal** - lesen Sie Fehlermeldungen aufmerksam

6. **Fragen Sie** - nutzen Sie die Kommentare im Code als Hilfe

## 🔧 Anforderungen

- Python 3.8+ installiert
- Texteditor oder IDE (empfohlen: VS Code)
- Webbrowser für HTML-Übungen
- Terminal/Kommandozeile Grundkenntnisse

## 📈 Fortschritt verfolgen

Jede Übung hat:
- ✅ **Aufgabenstellung** - was zu tun ist
- 🔍 **Beispiele** - wie es aussehen soll
- 💡 **Hints** - wenn Sie nicht weiterkommen
- ✅ **Tests** - um zu prüfen, ob es richtig ist

Viel Erfolg beim Lernen! 🎉

## Overview
This project is designed to provide a comprehensive learning unit that integrates Python programming and HTML web development. It includes exercises, utilities, and resources to facilitate learning and practice.

## Project Structure
The project is organized into the following directories and files:

- **src/**: Contains the source code for the Python application and HTML files.
  - **python/**: Contains Python scripts and modules.
    - **main.py**: Entry point for the Python application.
    - **exercises/**: Contains exercise-related scripts.
      - **practice.py**: Functions and classes for exercises.
    - **utils/**: Contains utility functions.
      - **helpers.py**: Utility functions for common tasks.
  - **html/**: Contains HTML files and styles.
    - **index.html**: Main landing page for the learning unit.
    - **exercises/**: Contains HTML files for exercises.
      - **practice.html**: Specific exercise in HTML format.
    - **css/**: Contains styles for the HTML files.
      - **styles.css**: Styles for the web pages.
  - **assets/**: Contains data files used by the Python application.
    - **data/**: Directory for data files (e.g., JSON, CSV).

- **tests/**: Contains unit tests for the project.
  - **test_python.py**: Unit tests for Python code.
  - **test_html/**: Tests for HTML components.

- **requirements.txt**: Lists the dependencies required for the Python project.

## Setup Instructions
1. Clone the repository to your local machine.
2. Navigate to the project directory.
3. Install the required Python packages using the command:
   ```
   pip install -r requirements.txt
   ```
4. Run the main Python application:
   ```
   python src/python/main.py
   ```

## Usage Guidelines
- Explore the `src/html/index.html` file to access various exercises and resources.
- Use the `src/python/exercises/practice.py` file to implement and test your Python exercises.
- Modify the `src/html/css/styles.css` file to customize the appearance of the HTML pages.

## Contribution
Feel free to contribute to this project by adding new exercises, improving existing code, or enhancing the documentation. Please submit a pull request for any changes you wish to propose.