# 🎓 Learning Unit Project

Eine **vollständige interaktive Lernplattform** für Python, JavaScript und HTML/CSS - von absoluten Grundlagen bis zu praktischen Projekten!

## ✨ Features

### 📚 **Umfassende Lernmaterialien**
- 🐍 **Python Grundlagen** - ~4.500 Zeilen detaillierte Tutorials
- 🟨 **JavaScript Grundlagen** - ~4.000 Zeilen mit DOM-Manipulation
- 🌐 **HTML/CSS Grundlagen** - ~4.500 Zeilen mit Flexbox & Responsive Design
- 📖 Alle auf Deutsch, für Anfänger optimiert
- 💡 Mit praktischen Beispielen und Code-Snippets

### 💻 **Zwei Lernmodi**

#### Terminal-Version
- 🖥️ Klassische Kommandozeilen-Übungen
- 🐍 12 Python Übungen (3 Level)
- 🟨 7 JavaScript Übungen (2 Level)
- ✍️ Multi-Line Code-Editor
- ✅ Automatische Code-Validierung

#### Web-Version
- 🌐 Moderne Browser-Oberfläche
- 🎨 Schönes, responsives Design
- 🐍 3 Python Übungen
- 🟨 7 JavaScript Übungen
- 🌐 6 HTML/CSS Übungen
- 📊 Fortschritts-Tracking
- 📖 Integrierte Lernmaterialien mit Markdown-Rendering
- ⚡ Live Code-Ausführung im Browser

### 🎯 **16 Praktische Übungen**
- Level 1: Absolute Grundlagen
- Level 2: Kontrollstrukturen & Logik
- Level 3: Fortgeschrittene Konzepte
- Alle mit Code-Templates und Validierung

## 📸 Screenshots

### Web-Interface
```
┌────────────────────────────────────────┐
│  📚 Lernmaterialien | 🐍 Python        │
│      🟨 JavaScript  | 🌐 HTML/CSS      │
├────────────────────────────────────────┤
│                                        │
│  [Python Grundlagen]  [JavaScript]    │
│      [HTML/CSS Grundlagen]            │
│                                        │
│  Empfohlener Lernpfad:                │
│  1. Python Grundlagen → Übungen        │
│  2. JavaScript → Übungen               │
│  3. HTML/CSS → Übungen                 │
└────────────────────────────────────────┘
```

## 🚀 Schnellstart

### Voraussetzungen
- Python 3.12+ (für Python-Übungen)
- Node.js 18+ (für JavaScript-Übungen)
- Moderne Browser (für Web-Version)

### Installation

```bash
# Repository klonen
git clone https://github.com/janquillfeldt/learning-unit-project.git
cd learning-unit-project

# Python-Umgebung erstellen (optional, empfohlen)
python3 -m venv .venv
source .venv/bin/activate  # Linux/Mac
# oder: .venv\Scripts\activate  # Windows

# Flask installieren (für Web-Version)
pip install -r requirements.txt
```

### Verwendung

#### 🌐 Web-Version (EMPFOHLEN)
```bash
cd web-version
python3 app.py

# Öffne im Browser: http://localhost:5000
```

#### 💻 Terminal-Version

**Python:**
```bash
cd terminal-version/python
python3 main.py
```

**JavaScript:**
```bash
cd terminal-version/javascript
node main.js
```

#### 📖 Lernmaterialien lesen
```bash
# Im Browser (Web-Version)
http://localhost:5000  → Tab "📚 Lernmaterialien"

# Oder direkt als Markdown
docs/python-grundlagen.md
docs/javascript-grundlagen.md
docs/html-css-grundlagen.md
```

## 📚 Empfohlener Lernpfad

### Für **komplette Anfänger** (15-20 Stunden):

```
Woche 1: Python
├── Tag 1-2: Python Grundlagen lesen (45 Min) + Level 1 Übungen (2h)
└── Tag 3-4: Python Level 2+3 Übungen (3h)

Woche 2: JavaScript
├── Tag 5-6: JavaScript Grundlagen lesen (45 Min) + Level 1 Übungen (2h)
└── Tag 7-8: JavaScript Level 2 Übungen + DOM-Manipulation (3h)

Woche 3: HTML/CSS
├── Tag 9-10: HTML/CSS Grundlagen lesen (50 Min) + Level 1 Übungen (2h)
└── Tag 11-12: CSS Level 2 (Flexbox, Responsive) (3h)

Woche 4+: Eigene Projekte!
```

### Für **Erfahrene** (5-8 Stunden):
1. Überfliege die Grundlagen-Guides (1h)
2. Mache Level 2+3 Übungen direkt (4-7h)
3. Baue eigene Projekte

## 📂 Projektstruktur

```
learning-unit-project/
├── docs/                          # 📖 Lernmaterialien
│   ├── python-grundlagen.md       # 🐍 Python Tutorial (~4.500 Zeilen)
│   ├── javascript-grundlagen.md   # 🟨 JavaScript Tutorial (~4.000 Zeilen)
│   ├── html-css-grundlagen.md     # 🌐 HTML/CSS Tutorial (~4.500 Zeilen)
│   └── README.md                  # Übersicht & Lernpfade
│
├── terminal-version/              # 💻 Kommandozeilen-Version
│   ├── python/                    # 12 Python Übungen (Level 1-3)
│   └── javascript/                # 7 JavaScript Übungen (Level 1-2)
│
├── web-version/                   # 🌐 Browser-Version
│   ├── app.py                     # Flask-Server
│   ├── templates/                 # HTML-Templates
│   │   ├── index.html            # Hauptseite mit Tab-Navigation
│   │   ├── exercise.html         # Übungs-Editor
│   │   └── learning.html         # Lernmaterial-Anzeige
│   └── static/                    # CSS/JS (auto-generiert)
│
├── README.md                      # Diese Datei
├── SCHNELLSTART.md               # Geführte Einführung
├── LERNMATERIALIEN.md            # Übersicht Lernmaterialien
├── WEB-UI-UPDATE.md              # Web-UI Changelog
├── requirements.txt               # Python-Dependencies
└── LICENSE                        # MIT License
```

## 🎓 Lernmaterialien Details

| Dokument | Umfang | Lesezeit | Inhalt |
|----------|--------|----------|--------|
| **Python Grundlagen** | ~8.500 Wörter | 45 Min | Variablen, Datentypen, Kontrollstrukturen, Funktionen, Listen, Dictionaries, Error Handling, 3 Beispielprogramme |
| **JavaScript Grundlagen** | ~9.000 Wörter | 45 Min | let/const, Datentypen, Funktionen (Arrow), Arrays (map/filter/reduce), Objekte, DOM, 3 Beispielprogramme |
| **HTML/CSS Grundlagen** | ~8.000 Wörter | 50 Min | HTML-Struktur, wichtige Tags, Formulare, CSS-Selektoren, Box Model, Flexbox, Responsive Design, 3 Beispiel-Webseiten |
| **Gesamt** | ~28.500 Wörter | ~2.5 Std | 180+ Code-Beispiele, 9 vollständige Programme |

## 🎯 Übungen Übersicht

### 🐍 Python (12 Übungen)
- **Level 1** (4): Variablen, Input, Listen, Funktionen
- **Level 2** (4): If-Else, Schleifen, Dictionaries, String-Methoden
- **Level 3** (4): List Comprehension, Error Handling, Datei-IO, OOP-Basics

### 🟨 JavaScript (7 Übungen)
- **Level 1** (4): Variablen, Math, Arrays, Funktionen
- **Level 2** (3): If-Else, Loops, Objekte

### 🌐 HTML/CSS (6 Übungen)
- **Level 1** (4): HTML-Struktur, Text-Formatierung, Links/Bilder, CSS-Basics
- **Level 2** (2): CSS-Klassen & IDs, Flexbox Layout

## 🛠️ Technologien

- **Backend**: Python 3.12+, Flask 2.3+
- **Frontend**: Vanilla JavaScript (ES6+), HTML5, CSS3
- **Runtime**: Node.js 18+ (für JavaScript-Übungen)
- **Code-Ausführung**: 
  - Python: `exec()` mit eingeschränktem Scope
  - JavaScript: Node.js subprocess mit Timeout
  - HTML/CSS: Browser-Preview (geplant)

## 📖 Verwendete Konzepte

### Pädagogisch:
- ✅ **Scaffolding**: Von einfach zu komplex
- ✅ **Learning by Doing**: Praxis vor Theorie
- ✅ **Immediate Feedback**: Sofortige Code-Validierung
- ✅ **Gamification**: Fortschritts-Tracking, Level-System
- ✅ **Multiple Representations**: Code + Output + Erklärung

### Technisch:
- ✅ **Progressive Enhancement**: Funktioniert mit/ohne JavaScript
- ✅ **Responsive Design**: Mobile-First Approach
- ✅ **Accessibility**: Semantisches HTML, ARIA-Labels
- ✅ **Security**: Input-Sanitization, restricted code execution
- ✅ **Performance**: Lazy Loading, Code-Splitting (geplant)

## 🤝 Beitragen

Beiträge sind willkommen! Hier sind einige Ideen:

### Neue Übungen
- [ ] Python Level 4: Async/Await, Decorators
- [ ] JavaScript Level 3: Promises, Fetch API
- [ ] HTML/CSS Level 3: Grid Layout, Animations

### Features
- [ ] User-Authentifizierung & Persistenz
- [ ] Code-Sharing (Gist-Integration)
- [ ] Live-Preview für HTML/CSS
- [ ] Syntax-Highlighting im Editor
- [ ] Autocomplete & IntelliSense
- [ ] Mehr Sprachen (TypeScript, React, etc.)

### Dokumentation
- [ ] Video-Tutorials
- [ ] Interaktive Demos
- [ ] Englische Übersetzung

**So tragen Sie bei:**
1. Fork das Repository
2. Erstellen Sie einen Feature-Branch (`git checkout -b feature/AmazingFeature`)
3. Committen Sie Ihre Änderungen (`git commit -m 'Add some AmazingFeature'`)
4. Pushen Sie zum Branch (`git push origin feature/AmazingFeature`)
5. Öffnen Sie einen Pull Request

## 📜 Lizenz

Dieses Projekt ist unter der [MIT License](LICENSE) lizenziert - siehe LICENSE-Datei für Details.

## 🙏 Danksagungen

- [Python.org](https://www.python.org/) für die hervorragende Dokumentation
- [MDN Web Docs](https://developer.mozilla.org/) für JavaScript/HTML/CSS Referenzen
- [Flask](https://flask.palletsprojects.com/) für das großartige Web-Framework
- Alle Open-Source Mitwirkenden

## 📧 Kontakt

**Projektlink:** [https://github.com/janquillfeldt/learning-unit-project](https://github.com/janquillfeldt/learning-unit-project)

**Fragen?** Öffnen Sie ein [Issue](https://github.com/janquillfeldt/learning-unit-project/issues)!

---

⭐ **Wenn Ihnen dieses Projekt gefällt, geben Sie ihm einen Stern!** ⭐

**Viel Erfolg beim Lernen! 🎓🚀**
