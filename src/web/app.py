#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python & HTML Lerneinheit - Web Interface
Einfache Flask-App für die Lernplattform
"""

from flask import Flask, render_template, request, jsonify, session
import os
import sys
import json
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

@app.route('/')
def index():
    """Hauptseite"""
    return render_template('index.html', exercises=PYTHON_EXERCISES)

@app.route('/exercise/<exercise_id>')
def exercise(exercise_id):
    """Einzelne Übung anzeigen"""
    exercise = next((ex for ex in PYTHON_EXERCISES if ex['id'] == exercise_id), None)
    if not exercise:
        return "Übung nicht gefunden", 404
    
    return render_template('exercise.html', exercise=exercise)

@app.route('/api/run_code', methods=['POST'])
def run_code():
    """Python-Code ausführen und Ergebnis zurückgeben"""
    try:
        data = request.get_json()
        code = data.get('code', '')
        exercise_id = data.get('exercise_id', '')
        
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
            exercise = next((ex for ex in PYTHON_EXERCISES if ex['id'] == exercise_id), None)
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
            'error': f"Serverfehler: {str(e)}"
        })

@app.route('/api/progress')
def get_progress():
    """Fortschritt des Benutzers abrufen"""
    # In einer echten App würde dies aus einer Datenbank kommen
    if 'completed_exercises' not in session:
        session['completed_exercises'] = []
    
    return jsonify({
        'completed': session['completed_exercises'],
        'total': len(PYTHON_EXERCISES)
    })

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
    print("📚 Python & HTML Lerneinheit - Web Edition")
    
    app.run(debug=True, host='0.0.0.0', port=5000)