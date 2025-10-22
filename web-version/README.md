# Python, JavaScript & HTML Lerneinheit - Web Version

## 🌐 Übersicht
Dies ist die **Web-basierte Version** der Lerneinheit mit einer modernen Browser-Oberfläche für **Python und JavaScript**.

## 🎯 Features
- ✅ Moderne Web-Benutzeroberfläche
- ✅ Integrierter Code-Editor mit Syntax-Highlighting
- ✅ Live Python-Code-Ausführung (Server-seitig)
- ✅ Live JavaScript-Code-Ausführung (Node.js)
- ✅ Visueller Fortschrittsbalken
- ✅ Responsive Design (Mobile + Desktop)
- ✅ Auto-Save der Code-Eingaben
- ✅ Sofortiges Feedback und Validierung
- ✅ Tab-Wechsel zwischen Python und JavaScript

## 🚀 Schnellstart

### 1. Voraussetzungen installieren:
```bash
# Flask für Python
pip install Flask

# Node.js für JavaScript (falls noch nicht installiert)
sudo apt install nodejs
```

### 2. Web-Server starten:
```bash
cd web-version
python app.py
```

### 3. Browser öffnen:
Öffnen Sie: **http://localhost:5000**

## 📁 Struktur
```
web-version/
├── app.py                   # Flask-Anwendung
├── templates/
│   ├── index.html          # Hauptseite mit Übungsübersicht
│   └── exercise.html       # Einzelne Übungsseite
└── static/
    ├── css/                # Stylesheets (zukünftig)
    └── js/                 # JavaScript (zukünftig)
```

## 🎨 Features im Detail

### 💻 Code-Editor
- Syntax-Highlighting (dunkles Theme)
- Tab-Unterstützung (4 Leerzeichen)
- Auto-Save im Browser
- Zeilennummerierung

### 🚀 Live-Ausführung
- Python-Code wird server-seitig ausgeführt
- Sicherheitsprüfungen gegen schädlichen Code
- Capture von stdout/stderr
- Fehlerbehandlung mit aussagekräftigen Meldungen

### 📊 Fortschrittsverfolgung
- Session-basierte Speicherung
- Visueller Fortschrittsbalken
- Statistiken (Abgeschlossen/Gesamt/Prozent)
- Übungen als "abgeschlossen" markieren

### 📱 Responsive Design
- Funktioniert auf Desktop, Tablet und Mobile
- Touch-freundliche Bedienung
- Adaptives Layout

## 🔒 Sicherheit

Die Web-Version implementiert grundlegende Sicherheitsmaßnahmen:
- Verbot von gefährlichen Imports (`os`, `sys`, `exec`, `eval`)
- Code-Ausführung in eingeschränktem Kontext
- Nur erlaubte Built-in-Funktionen verfügbar

**⚠️ WICHTIG**: Dies ist eine Lernumgebung, KEIN Produktionssystem!
Verwenden Sie sie nur in vertrauenswürdigen Netzwerken.

## 🎓 Verfügbare Übungen

Aktuell implementiert (weitere folgen):
- **1.1**: Erste Variable (⭐)
- **1.2**: Zahlen rechnen (⭐)
- **1.3**: Input verwenden (⭐)

## 🔧 Technologie-Stack

- **Backend**: Flask 2.3+
- **Frontend**: Vanilla JavaScript, HTML5, CSS3
- **Template-Engine**: Jinja2
- **Python-Version**: 3.8+

## 🛠️ Entwicklung

### Neue Übung hinzufügen:
Bearbeiten Sie `app.py` und fügen Sie ein neues Objekt zu `PYTHON_EXERCISES` hinzu:

```python
{
    "id": "1.4",
    "title": "Neuer Titel",
    "level": 1,
    "difficulty": "⭐",
    "description": "Beschreibung",
    "code_template": "# Code-Vorlage\n",
    "tests": ["test1", "test2"],
    "expected_output": "Erwartete Ausgabe"
}
```

### Templates anpassen:
- `templates/index.html` - Hauptseite
- `templates/exercise.html` - Übungsseite

## 📈 Zukünftige Features

- [ ] Persistente Datenbank (SQLite/PostgreSQL)
- [ ] Benutzer-Authentifizierung
- [ ] Mehr Übungen (Level 2 & 3)
- [ ] Code-Sharing zwischen Benutzern
- [ ] Leaderboard
- [ ] Syntax-Highlighting-Verbesserungen
- [ ] Dark/Light Mode Toggle

## 🐛 Bekannte Einschränkungen

- `input()` wird aktuell mit Dummy-Daten simuliert
- Keine echte Benutzerverwaltung
- Session-Daten gehen bei Server-Neustart verloren
- Limitierte Code-Ausführungszeit

## 📖 Weitere Informationen

Siehe Haupt-README.md im Projekt-Root für allgemeine Informationen.

## 🤝 Beitragen

Verbesserungsvorschläge willkommen! Mögliche Bereiche:
- Neue Übungen erstellen
- UI/UX-Verbesserungen
- Sicherheitsverbesserungen
- Testing

## 📝 Lizenz

Teil des Python & HTML Lerneinheit Projekts.
