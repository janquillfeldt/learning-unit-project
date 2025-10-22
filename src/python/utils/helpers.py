#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python Lerneinheit - Hilfsfunktionen
Nützliche Funktionen für die Übungen und Projekte
"""

import os
import sys
import time
import json
import random
import string
from datetime import datetime
from typing import List, Dict, Any, Union, Optional

# =============================================================================
# AUSGABE UND FORMATIERUNG
# =============================================================================

def print_colored(text: str, color: str = "default") -> None:
    """
    Gibt Text in verschiedenen Farben aus (für Terminals mit Farbunterstützung)
    
    Args:
        text: Der auszugebende Text
        color: Die Farbe ('red', 'green', 'blue', 'yellow', 'purple', 'cyan')
    """
    colors = {
        'red': '\033[91m',
        'green': '\033[92m',
        'blue': '\033[94m',
        'yellow': '\033[93m',
        'purple': '\033[95m',
        'cyan': '\033[96m',
        'white': '\033[97m',
        'bold': '\033[1m',
        'underline': '\033[4m',
        'end': '\033[0m'
    }
    
    if color in colors:
        print(f"{colors[color]}{text}{colors['end']}")
    else:
        print(text)

def print_box(text: str, width: int = 60, char: str = "=") -> None:
    """
    Gibt Text in einer schönen Box aus
    
    Args:
        text: Der Text in der Box
        width: Breite der Box
        char: Zeichen für den Rahmen
    """
    border = char * width
    padding = (width - len(text) - 2) // 2
    content = f"{char}{' ' * padding}{text}{' ' * padding}{char}"
    
    # Justierung falls ungerade Länge
    if len(content) < width:
        content += " "
    
    print(border)
    print(content)
    print(border)

def validate_input(user_input, expected_type):
    """Validiert Benutzereingaben"""
    if not isinstance(user_input, expected_type):
        raise ValueError(f"Expected input of type {expected_type.__name__}, got {type(user_input).__name__}")

def format_data(data):
    """Formatiert Daten für die Ausgabe"""
    return str(data).strip()

# =============================================================================
# EINGABE UND VALIDIERUNG  
# =============================================================================

def get_valid_input(prompt: str, valid_options: List[str] = None, 
                   input_type: type = str, min_val: float = None, 
                   max_val: float = None) -> Any:
    """
    Holt validierte Eingabe vom Benutzer
    
    Args:
        prompt: Eingabeaufforderung
        valid_options: Liste gültiger Optionen (falls gegeben)
        input_type: Erwarteter Typ (str, int, float)
        min_val: Minimalwert (für Zahlen)
        max_val: Maximalwert (für Zahlen)
    
    Returns:
        Die validierte Eingabe
    """
    while True:
        try:
            user_input = input(prompt).strip()
            
            if input_type == str:
                if valid_options and user_input.lower() not in [opt.lower() for opt in valid_options]:
                    print(f"Ungültige Eingabe. Mögliche Optionen: {', '.join(valid_options)}")
                    continue
                return user_input
            
            elif input_type in [int, float]:
                value = input_type(user_input)
                
                if min_val is not None and value < min_val:
                    print(f"Wert muss mindestens {min_val} sein.")
                    continue
                    
                if max_val is not None and value > max_val:
                    print(f"Wert darf höchstens {max_val} sein.")
                    continue
                    
                return value
                
        except ValueError:
            print(f"Bitte geben Sie einen gültigen {input_type.__name__} ein.")
        except KeyboardInterrupt:
            print("\n\nProgramm beendet.")
            sys.exit(0)

def yes_no_question(question: str) -> bool:
    """
    Stellt eine Ja/Nein-Frage
    
    Args:
        question: Die Frage
        
    Returns:
        True für Ja, False für Nein
    """
    answer = get_valid_input(f"{question} (ja/nein): ", ['ja', 'j', 'nein', 'n', 'yes', 'y', 'no'])
    return answer.lower() in ['ja', 'j', 'yes', 'y']

# =============================================================================
# NÜTZLICHE ALGORITHMEN
# =============================================================================

def is_palindrome(text: str) -> bool:
    """Prüft, ob ein Text ein Palindrom ist"""
    cleaned = ''.join(char.lower() for char in text if char.isalnum())
    return cleaned == cleaned[::-1]

def fibonacci(n: int) -> List[int]:
    """Generiert Fibonacci-Folge bis n Elemente"""
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    
    fib = [0, 1]
    for i in range(2, n):
        fib.append(fib[i-1] + fib[i-2])
    
    return fib

def is_prime(number: int) -> bool:
    """Prüft, ob eine Zahl eine Primzahl ist"""
    if number < 2:
        return False
    if number == 2:
        return True
    if number % 2 == 0:
        return False
    
    for i in range(3, int(number ** 0.5) + 1, 2):
        if number % i == 0:
            return False
    
    return True

# =============================================================================
# DATEIVERWALTUNG
# =============================================================================

def safe_file_write(filename: str, content: str, encoding: str = 'utf-8') -> bool:
    """Schreibt sicher in eine Datei mit Fehlerbehandlung"""
    try:
        os.makedirs(os.path.dirname(filename), exist_ok=True)
        
        with open(filename, 'w', encoding=encoding) as file:
            file.write(content)
        return True
    except Exception as e:
        print(f"Fehler beim Schreiben in {filename}: {e}")
        return False

def safe_file_read(filename: str, encoding: str = 'utf-8') -> Optional[str]:
    """Liest sicher aus einer Datei mit Fehlerbehandlung"""
    try:
        with open(filename, 'r', encoding=encoding) as file:
            return file.read()
    except FileNotFoundError:
        print(f"Datei {filename} nicht gefunden.")
        return None
    except Exception as e:
        print(f"Fehler beim Lesen von {filename}: {e}")
        return None

if __name__ == "__main__":
    print("🛠️ Python Lerneinheit - Hilfsfunktionen")
    print("Diese Datei enthält nützliche Funktionen für die Übungen.")
    print_colored("Dies ist farbiger Text!", "green")
    print_box("Willkommen zu den Hilfsfunktionen!")