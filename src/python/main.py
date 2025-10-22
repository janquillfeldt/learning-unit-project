#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python & HTML Lerneinheit - Hauptprogramm
Von absoluten Grundlagen bis zu praktischen Anwendungen

Dieses Programm bietet eine interaktive Übersicht über alle verfügbaren Lernmodule
und leitet zu den entsprechenden Übungen weiter.
"""

import os
import sys
import webbrowser

def show_welcome():
    """Zeigt die Willkommensnachricht"""
    print("🎉 WILLKOMMEN ZUR PYTHON & HTML LERNEINHEIT! 🎉")
    print("="*60)
    print("Von Null zum Anwendungsprofi")
    print("="*60)
    
    print("""
📚 Was Sie in dieser Lerneinheit erwartet:

🐍 PYTHON-TRACK:
   ⭐ Level 1: Absolute Grundlagen (Variablen, Input, Berechnungen)
   ⭐⭐ Level 2: Kontrollstrukturen (If-else, Schleifen, Listen)  
   ⭐⭐⭐ Level 3: Funktionen & Fortgeschrittenes (Dateien, Fehlerbehandlung)

🌐 HTML/CSS-TRACK:
   ⭐ Level 1: HTML Grundlagen (Tags, Listen, Links)
   ⭐⭐ Level 2: CSS Styling (Farben, Layout, Selektoren)
   ⭐⭐⭐ Level 3: Responsive Design (Flexbox, Grid, Media Queries)

🎯 LERNZIELE:
   ✅ Keine Vorkenntnisse erforderlich
   ✅ Praxisnahe Übungen mit sofortigem Feedback
   ✅ Von einfachsten Konzepten bis zu echten Projekten
   ✅ Selbstständiges Lernen in Ihrem Tempo
    """)

def show_main_menu():
    """Zeigt das Hauptmenü"""
    print("\n" + "="*60)
    print("🚀 HAUPTMENÜ - Wählen Sie Ihren Lernpfad")
    print("="*60)
    
    print("  1. 🐍 Python Übungen starten")
    print("  2. 🌐 HTML/CSS Übungen (Browser öffnen)")
    print("  3. 📊 Lernfortschritt anzeigen")
    print("  4. 🛠️ Hilfsfunktionen testen")
    print("  5. 📖 Dokumentation anzeigen")
    print("  6. ❌ Beenden")
    print("="*60)

def start_python_exercises():
    """Startet die Python-Übungen"""
    print("🐍 Starte Python-Übungen...")
    
    try:
        exercise_path = os.path.join(os.path.dirname(__file__), 'exercises', 'practice.py')
        
        if os.path.exists(exercise_path):
            print(f"📁 Lade Übungen aus: {exercise_path}")
            import subprocess
            subprocess.run([sys.executable, exercise_path])
        else:
            print(f"❌ Übungsdatei nicht gefunden: {exercise_path}")
            
    except Exception as e:
        print(f"❌ Fehler beim Starten der Python-Übungen: {e}")

def open_html_exercises():
    """Öffnet die HTML/CSS-Übungen im Browser"""
    print("🌐 Öffne HTML/CSS-Übungen im Browser...")
    
    try:
        html_path = os.path.join(os.path.dirname(__file__), '..', 'html', 'exercises', 'practice.html')
        html_path = os.path.abspath(html_path)
        
        if os.path.exists(html_path):
            file_url = f"file://{html_path}"
            webbrowser.open(file_url)
            print("✅ HTML-Übungen im Browser geöffnet!")
        else:
            print(f"❌ HTML-Datei nicht gefunden: {html_path}")
            
    except Exception as e:
        print(f"❌ Fehler beim Öffnen der HTML-Übungen: {e}")

def show_progress():
    """Zeigt den Lernfortschritt"""
    print("📊 Lernfortschritt-Übersicht")
    print("-" * 40)
    
    # Beispiel-Fortschritt
    levels = [
        ("Python Level 1", 3, 4),
        ("Python Level 2", 1, 4), 
        ("Python Level 3", 0, 4),
        ("HTML Level 1", 2, 4),
        ("HTML Level 2", 0, 3),
        ("HTML Level 3", 0, 3)
    ]
    
    for name, completed, total in levels:
        percentage = int((completed / total) * 100) if total > 0 else 0
        bar = "█" * (percentage // 5) + "░" * (20 - percentage // 5)
        print(f"{name:<15} [{bar}] {percentage:3d}% ({completed}/{total})")

def main():
    """Hauptfunktion"""
    show_welcome()
    
    while True:
        show_main_menu()
        
        try:
            choice = input("\n👉 Ihre Wahl (1-6): ").strip()
            
            if choice == "1":
                start_python_exercises()
            elif choice == "2":
                open_html_exercises()
            elif choice == "3":
                show_progress()
            elif choice == "4":
                print("🛠️ Hilfsfunktionen werden getestet...")
                try:
                    from utils.helpers import print_colored
                    print_colored("✅ Hilfsfunktionen funktionieren!", "green")
                except:
                    print("⚠️ Hilfsfunktionen nicht verfügbar")
            elif choice == "5":
                print("📖 Öffne README.md für vollständige Dokumentation")
            elif choice == "6":
                print("👋 Auf Wiedersehen! Viel Erfolg beim Lernen!")
                break
            else:
                print("❌ Ungültige Auswahl. Bitte wählen Sie 1-6.")
            
            if choice != "6":
                input("\n⏸️  Drücken Sie Enter zum Fortfahren...")
                
        except KeyboardInterrupt:
            print("\n\n👋 Programm beendet. Auf Wiedersehen!")
            break

if __name__ == "__main__":
    main()