#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python, JavaScript & HTML Lerneinheit - Web Interface
Einfache Flask-App für die Lernplattform
"""

from flask import Flask, render_template, request, jsonify, session
import os
import sys
import json
import re
from datetime import datetime

# Pfad zur Python-Module hinzufügen
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'python'))

app = Flask(__name__)
app.secret_key = 'learning-unit-secret-key-2025'

# Globale Datenstruktur für Übungen
PYTHON_EXERCISES = [
    {
        "id": "1.1",
        "title": "Erste Variable",
        "level": 1,
        "difficulty": "⭐",
        "description": "Erstellen Sie Variablen und geben Sie Werte aus",
        "code_template": "# Erstellen Sie eine Variable 'mein_name' mit Ihrem Namen\n# Geben Sie eine Begrüßung aus\n\n",
        "tests": ["mein_name", "print"],
        "expected_output": "Hallo"
    },
    {
        "id": "1.2", 
        "title": "Zahlen rechnen",
        "level": 1,
        "difficulty": "⭐",
        "description": "Rechnen Sie mit Zahlen und Variablen",
        "code_template": "# Erstellen Sie zwei Variablen: zahl1 = 15, zahl2 = 7\n# Berechnen Sie: Addition, Subtraktion, Multiplikation, Division\n\n",
        "tests": ["22", "8", "105"],
        "expected_output": "22"
    },
    {
        "id": "1.3",
        "title": "Input verwenden", 
        "level": 1,
        "difficulty": "⭐",
        "description": "Erfassen Sie Benutzereingaben",
        "code_template": "# Fragen Sie nach Name und Alter\n# Geben Sie eine personalisierte Nachricht aus\n\n",
        "tests": ["input(", "int(", "print("],
        "expected_output": "Hallo"
    }
]

HTML_CSS_EXERCISES = [
    {
        "id": "html-1.1",
        "title": "Erste HTML-Seite",
        "level": 1,
        "difficulty": "⭐",
        "language": "html",
        "description": "Erstellen Sie eine einfache HTML-Seite mit Grundstruktur",
        "code_template": "<!-- Erstellen Sie eine HTML-Seite mit:\n- DOCTYPE\n- html, head, body Tags\n- title: 'Meine erste Seite'\n- h1 Überschrift und Paragraph -->\n\n",
        "tests": ["<!DOCTYPE html>", "<head>", "<body>", "<h1>"],
        "expected_output": "HTML"
    },
    {
        "id": "html-1.2",
        "title": "Text formatieren",
        "level": 1,
        "difficulty": "⭐",
        "language": "html",
        "description": "Formatieren Sie Text mit HTML-Tags",
        "code_template": "<!-- Erstellen Sie:\n- Eine h2 Überschrift\n- Einen Paragraph mit <strong> und <em> Text\n- Eine Liste (ul/li) mit 3 Punkten -->\n\n",
        "tests": ["<h2>", "<p>", "<strong>", "<ul>", "<li>"],
        "expected_output": "formatiert"
    },
    {
        "id": "html-1.3",
        "title": "Links und Bilder",
        "level": 1,
        "difficulty": "⭐",
        "language": "html",
        "description": "Fügen Sie Links und Bilder ein",
        "code_template": "<!-- Erstellen Sie:\n- Einen Link zu google.de\n- Ein Bild (beliebige URL)\n- Vergessen Sie alt-Text nicht! -->\n\n",
        "tests": ["<a href=", "<img src=", "alt="],
        "expected_output": "Link"
    },
    {
        "id": "css-1.1",
        "title": "Erste CSS-Styles",
        "level": 1,
        "difficulty": "⭐",
        "language": "html",
        "description": "Stylen Sie HTML mit CSS",
        "code_template": "<!DOCTYPE html>\n<html>\n<head>\n<style>\n/* Schreiben Sie CSS hier:\n- h1 in Farbe blue\n- p mit font-size: 18px\n- body mit background-color */\n</style>\n</head>\n<body>\n<h1>Überschrift</h1>\n<p>Text</p>\n</body>\n</html>",
        "tests": ["color:", "font-size:", "background-color:"],
        "expected_output": "CSS"
    },
    {
        "id": "css-2.1",
        "title": "CSS Klassen",
        "level": 2,
        "difficulty": "⭐⭐",
        "language": "html",
        "description": "Arbeiten Sie mit CSS-Klassen und IDs",
        "code_template": "<!DOCTYPE html>\n<html>\n<head>\n<style>\n/* Erstellen Sie:\n- .highlight Klasse (gelber Hintergrund)\n- #header ID (große Schrift)\n- button:hover Effekt */\n</style>\n</head>\n<body>\n<!-- Wenden Sie die Klassen an -->\n</body>\n</html>",
        "tests": [".highlight", "#header", ":hover"],
        "expected_output": "Klassen"
    },
    {
        "id": "css-2.2",
        "title": "Flexbox Layout",
        "level": 2,
        "difficulty": "⭐⭐",
        "language": "html",
        "description": "Erstellen Sie ein Layout mit Flexbox",
        "code_template": "<!DOCTYPE html>\n<html>\n<head>\n<style>\n/* Erstellen Sie ein Flexbox-Layout:\n- .container mit display: flex\n- justify-content: center\n- 3 .box Elemente nebeneinander */\n</style>\n</head>\n<body>\n<!-- Fügen Sie HTML ein -->\n</body>\n</html>",
        "tests": ["display: flex", "justify-content:", ".box"],
        "expected_output": "Flexbox"
    }
]

JAVASCRIPT_EXERCISES = [
    {
        "id": "js-1.1",
        "title": "Erste Variable",
        "level": 1,
        "difficulty": "⭐",
        "language": "javascript",
        "description": "Erstellen Sie JavaScript-Variablen und geben Sie Werte aus",
        "code_template": "// Erstellen Sie eine Variable 'meinName' mit Ihrem Namen\n// Geben Sie eine Begrüßung mit console.log() aus\n\n",
        "tests": ["let", "const", "console.log"],
        "expected_output": "Hallo"
    },
    {
        "id": "js-1.2",
        "title": "Zahlen rechnen",
        "level": 1,
        "difficulty": "⭐",
        "language": "javascript",
        "description": "Rechnen Sie mit Zahlen in JavaScript",
        "code_template": "// Erstellen Sie zwei Variablen: zahl1 = 15, zahl2 = 7\n// Berechnen Sie: Addition, Subtraktion, Multiplikation, Division\n\n",
        "tests": ["22", "8", "105"],
        "expected_output": "22"
    },
    {
        "id": "js-1.3",
        "title": "Arrays (Listen)",
        "level": 1,
        "difficulty": "⭐",
        "language": "javascript",
        "description": "Arbeiten Sie mit JavaScript Arrays",
        "code_template": "// Erstellen Sie ein Array mit Lieblingsfarben\n// Fügen Sie eine Farbe hinzu (.push())\n// Geben Sie die Anzahl aus (.length)\n\n",
        "tests": ["[", ".push", ".length"],
        "expected_output": "4"
    },
    {
        "id": "js-1.4",
        "title": "Funktionen",
        "level": 1,
        "difficulty": "⭐",
        "language": "javascript",
        "description": "Erstellen Sie JavaScript-Funktionen",
        "code_template": "// Erstellen Sie eine Funktion 'begruessen'\n// Die Funktion soll einen Namen als Parameter nehmen\n// Und eine Begrüßung ausgeben\n\n",
        "tests": ["function", "(", "console.log"],
        "expected_output": "Hallo"
    },
    {
        "id": "js-2.1",
        "title": "If-Else Bedingungen",
        "level": 2,
        "difficulty": "⭐⭐",
        "language": "javascript",
        "description": "Verwenden Sie if-else in JavaScript",
        "code_template": "// Erstellen Sie eine Altersüberprüfung\n// unter 18: \"minderjährig\"\n// ab 18: \"volljährig\"\n\nlet alter = 20;\n",
        "tests": ["if", "else", "console.log"],
        "expected_output": "volljährig"
    },
    {
        "id": "js-2.2",
        "title": "For-Schleife",
        "level": 2,
        "difficulty": "⭐⭐",
        "language": "javascript",
        "description": "Nutzen Sie Schleifen in JavaScript",
        "code_template": "// Zählen Sie von 1 bis 10 mit einer for-Schleife\n// Geben Sie jede Zahl aus\n\n",
        "tests": ["for", "console.log", "++"],
        "expected_output": "1"
    },
    {
        "id": "js-2.3",
        "title": "Objekte",
        "level": 2,
        "difficulty": "⭐⭐",
        "language": "javascript",
        "description": "Arbeiten Sie mit JavaScript-Objekten",
        "code_template": "// Erstellen Sie ein Personen-Objekt\n// Mit name, alter und stadt\n// Geben Sie alle Eigenschaften aus\n\n",
        "tests": ["{", ":", "console.log"],
        "expected_output": "name"
    }
]

ALL_EXERCISES = PYTHON_EXERCISES + JAVASCRIPT_EXERCISES + HTML_CSS_EXERCISES

# Lernmaterialien laden
LEARNING_MATERIALS = {
    'python': {
        'title': 'Python Grundlagen',
        'file': 'python-grundlagen.md',
        'icon': '🐍',
        'description': 'Vollständige Einführung in Python - Von Variablen bis Error Handling',
        'reading_time': '45 Minuten'
    },
    'javascript': {
        'title': 'JavaScript Grundlagen',
        'file': 'javascript-grundlagen.md',
        'icon': '🟨',
        'description': 'JavaScript von Grund auf - Inkl. DOM-Manipulation',
        'reading_time': '45 Minuten'
    },
    'html-css': {
        'title': 'HTML & CSS Grundlagen',
        'file': 'html-css-grundlagen.md',
        'icon': '🌐',
        'description': 'Webseiten erstellen mit HTML & CSS - Inkl. Flexbox & Responsive Design',
        'reading_time': '50 Minuten'
    }
}

@app.route('/')
def index():
    """Hauptseite"""
    return render_template('index.html', 
                         python_exercises=PYTHON_EXERCISES,
                         javascript_exercises=JAVASCRIPT_EXERCISES,
                         html_css_exercises=HTML_CSS_EXERCISES,
                         learning_materials=LEARNING_MATERIALS)

@app.route('/exercise/<exercise_id>')
def exercise(exercise_id):
    """Einzelne Übung anzeigen"""
    exercise = next((ex for ex in ALL_EXERCISES if ex['id'] == exercise_id), None)
    if not exercise:
        return "Übung nicht gefunden", 404
    
    return render_template('exercise.html', exercise=exercise)

@app.route('/api/run_code', methods=['POST'])
def run_code():
    """Code ausführen (Python oder JavaScript) und Ergebnis zurückgeben"""
    try:
        data = request.get_json()
        code = data.get('code', '')
        exercise_id = data.get('exercise_id', '')
        language = data.get('language', 'python')
        
        # JavaScript-Code ausführen
        if language == 'javascript' or (exercise_id and exercise_id.startswith('js-')):
            return run_javascript_code(code, exercise_id)
        
        # Python-Code ausführen (bisheriger Code)
        return run_python_code(code, exercise_id)
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f"Serverfehler: {str(e)}"
        })

def run_javascript_code(code, exercise_id):
    """JavaScript-Code mit Node.js ausführen"""
    import subprocess
    import tempfile
    
    try:
        # Temporäre Datei für JavaScript-Code
        with tempfile.NamedTemporaryFile(mode='w', suffix='.js', delete=False) as f:
            f.write(code)
            temp_file = f.name
        
        # JavaScript mit Node.js ausführen
        result = subprocess.run(
            ['node', temp_file],
            capture_output=True,
            text=True,
            timeout=5
        )
        
        # Temporäre Datei löschen
        os.unlink(temp_file)
        
        output = result.stdout
        errors = result.stderr
        
        # Übung-spezifische Validierung
        exercise = next((ex for ex in JAVASCRIPT_EXERCISES if ex['id'] == exercise_id), None)
        validation_passed = False
        
        if exercise:
            tests_passed = 0
            for test in exercise['tests']:
                if test in code or test in output:
                    tests_passed += 1
            validation_passed = tests_passed >= len(exercise['tests']) - 1
        
        return jsonify({
            'success': True,
            'output': output,
            'errors': errors if errors else None,
            'validation_passed': validation_passed
        })
        
    except subprocess.TimeoutExpired:
        return jsonify({
            'success': False,
            'error': "Code-Ausführung dauerte zu lange (Timeout nach 5 Sekunden)"
        })
    except FileNotFoundError:
        return jsonify({
            'success': False,
            'error': "Node.js nicht gefunden! Bitte installieren Sie Node.js."
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f"JavaScript-Fehler: {str(e)}"
        })

def run_python_code(code, exercise_id):
    """Python-Code ausführen und Ergebnis zurückgeben"""
    try:
        # Sicherheitsprüfung - nur erlaubte Befehle
        forbidden = ['import os', 'import sys', 'exec', 'eval', '__']
        for item in forbidden:
            if item in code:
                return jsonify({
                    'success': False,
                    'error': f"Sicherheitswarnung: '{item}' ist nicht erlaubt!"
                })
        
        # Code in sicherem Kontext ausführen
        output = []
        errors = []
        
        # Output erfassen
        import io
        import sys
        from contextlib import redirect_stdout, redirect_stderr
        
        stdout_capture = io.StringIO()
        stderr_capture = io.StringIO()
        
        # Einfache Eingabe-Simulation für input()
        if 'input(' in code:
            # Ersetze input() mit vordefinierten Werten für Demo
            code = code.replace('input("Wie heißen Sie? ")', '"Max Mustermann"')
            code = code.replace('input("Wie alt sind Sie? ")', '"25"')
            code = code.replace('input(', '"Test-Eingabe" #input(')
        
        try:
            with redirect_stdout(stdout_capture), redirect_stderr(stderr_capture):
                # Lokale Variablen für Code-Ausführung
                local_vars = {}
                exec(code, {"__builtins__": {"print": print, "len": len, "str": str, "int": int, "float": float}}, local_vars)
            
            output = stdout_capture.getvalue()
            error_output = stderr_capture.getvalue()
            
            if error_output:
                errors.append(error_output)
            
            # Übung-spezifische Validierung
            exercise = next((ex for ex in ALL_EXERCISES if ex['id'] == exercise_id), None)
            validation_passed = False
            
            if exercise:
                # Prüfe ob alle Tests erfüllt sind
                tests_passed = 0
                for test in exercise['tests']:
                    if test in code.lower() or test in output:
                        tests_passed += 1
                
                validation_passed = tests_passed >= len(exercise['tests']) - 1
            
            return jsonify({
                'success': True,
                'output': output,
                'errors': errors,
                'validation_passed': validation_passed,
                'variables': list(local_vars.keys())
            })
            
        except Exception as e:
            return jsonify({
                'success': False,
                'error': str(e),
                'output': stdout_capture.getvalue()
            })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f"Python-Fehler: {str(e)}"
        })

@app.route('/api/progress')
def get_progress():
    """Fortschritt des Benutzers abrufen"""
    # In einer echten App würde dies aus einer Datenbank kommen
    if 'completed_exercises' not in session:
        session['completed_exercises'] = []
    
    return jsonify({
        'completed': session['completed_exercises'],
        'total_python': len(PYTHON_EXERCISES),
        'total_javascript': len(JAVASCRIPT_EXERCISES),
        'total_html_css': len(HTML_CSS_EXERCISES),
        'total': len(ALL_EXERCISES)
    })

@app.route('/learning/<material>')
def learning_material(material):
    """Lernmaterial anzeigen"""
    if material not in LEARNING_MATERIALS:
        return "Lernmaterial nicht gefunden", 404
    
    # Lade Markdown-Datei
    docs_path = os.path.join(os.path.dirname(__file__), '..', 'docs', LEARNING_MATERIALS[material]['file'])
    
    try:
        with open(docs_path, 'r', encoding='utf-8') as f:
            markdown_content = f.read()
        
        # Einfaches Markdown zu HTML (basic conversion)
        html_content = markdown_to_html(markdown_content)
        
        return render_template('learning.html', 
                             material=LEARNING_MATERIALS[material],
                             content=html_content,
                             material_id=material)
    except FileNotFoundError:
        return "Lernmaterial-Datei nicht gefunden", 404

def markdown_to_html(markdown_text):
    """Einfache Markdown zu HTML Konvertierung"""
    html = markdown_text
    
    # Code-Blöcke (```)
    html = re.sub(r'```python\n(.*?)\n```', r'<pre><code>\1</code></pre>', html, flags=re.DOTALL)
    html = re.sub(r'```javascript\n(.*?)\n```', r'<pre><code>\1</code></pre>', html, flags=re.DOTALL)
    html = re.sub(r'```html\n(.*?)\n```', r'<pre><code>\1</code></pre>', html, flags=re.DOTALL)
    html = re.sub(r'```css\n(.*?)\n```', r'<pre><code>\1</code></pre>', html, flags=re.DOTALL)
    html = re.sub(r'```\n(.*?)\n```', r'<pre><code>\1</code></pre>', html, flags=re.DOTALL)
    
    # Überschriften
    html = re.sub(r'^#### (.*?)$', r'<h4>\1</h4>', html, flags=re.MULTILINE)
    html = re.sub(r'^### (.*?)$', r'<h3>\1</h3>', html, flags=re.MULTILINE)
    html = re.sub(r'^## (.*?)$', r'<h2>\1</h2>', html, flags=re.MULTILINE)
    html = re.sub(r'^# (.*?)$', r'<h1>\1</h1>', html, flags=re.MULTILINE)
    
    # Bold & Italic
    html = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', html)
    html = re.sub(r'\*(.*?)\*', r'<em>\1</em>', html)
    
    # Inline Code
    html = re.sub(r'`([^`]+)`', r'<code>\1</code>', html)
    
    # Links
    html = re.sub(r'\[(.*?)\]\((.*?)\)', r'<a href="\2" target="_blank">\1</a>', html)
    
    # Listen
    lines = html.split('\n')
    in_list = False
    result = []
    
    for line in lines:
        if line.strip().startswith('- '):
            if not in_list:
                result.append('<ul>')
                in_list = True
            result.append('<li>' + line.strip()[2:] + '</li>')
        elif line.strip().startswith('* '):
            if not in_list:
                result.append('<ul>')
                in_list = True
            result.append('<li>' + line.strip()[2:] + '</li>')
        else:
            if in_list:
                result.append('</ul>')
                in_list = False
            if line.strip() and not line.startswith('<'):
                result.append('<p>' + line + '</p>')
            else:
                result.append(line)
    
    if in_list:
        result.append('</ul>')
    
    return '\n'.join(result)

@app.route('/api/complete_exercise', methods=['POST'])
def complete_exercise():
    """Übung als abgeschlossen markieren"""
    data = request.get_json()
    exercise_id = data.get('exercise_id')
    
    if 'completed_exercises' not in session:
        session['completed_exercises'] = []
    
    if exercise_id not in session['completed_exercises']:
        session['completed_exercises'].append(exercise_id)
    
    return jsonify({'success': True})

if __name__ == '__main__':
    # Templates-Ordner erstellen falls nicht vorhanden
    templates_dir = os.path.join(os.path.dirname(__file__), 'templates')
    static_dir = os.path.join(os.path.dirname(__file__), 'static')
    
    os.makedirs(templates_dir, exist_ok=True)
    os.makedirs(static_dir, exist_ok=True)
    
    print("🌐 Starte Web-Interface auf http://localhost:5000")
    print("📚 Python, JavaScript & HTML/CSS Lerneinheit - Web Edition")
    print("=" * 60)
    print(f"📖 Lernmaterialien: {len(LEARNING_MATERIALS)} Guides")
    print(f"🐍 Python-Übungen: {len(PYTHON_EXERCISES)} Übungen")
    print(f"🟨 JavaScript-Übungen: {len(JAVASCRIPT_EXERCISES)} Übungen")
    print(f"🌐 HTML/CSS-Übungen: {len(HTML_CSS_EXERCISES)} Übungen")
    print(f"📊 GESAMT: {len(ALL_EXERCISES)} Übungen")
    print("=" * 60)
    
    app.run(debug=True, host='0.0.0.0', port=5000)