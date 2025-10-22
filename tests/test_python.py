#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Python Lerneinheit - Unit Tests
Tests für die Hilfsfunktionen und Übungen
"""

import unittest
import sys
import os

# Pfad zur src-Verzeichnis hinzufügen
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src', 'python'))

from utils.helpers import (
    validate_input, format_data, is_palindrome, fibonacci, 
    is_prime, safe_file_write, safe_file_read
)

class TestInputValidation(unittest.TestCase):
    """Tests für Eingabe-Validierung"""
    
    def test_validate_input_correct_type(self):
        """Test für korrekte Typvalidierung"""
        # String-Validierung
        validate_input("test", str)  # Sollte nicht fehlschlagen
        
        # Integer-Validierung
        validate_input(42, int)  # Sollte nicht fehlschlagen
        
        # Float-Validierung
        validate_input(3.14, float)  # Sollte nicht fehlschlagen
    
    def test_validate_input_wrong_type(self):
        """Test für falsche Typvalidierung"""
        # String erwartet, Integer gegeben
        with self.assertRaises(ValueError):
            validate_input(42, str)
        
        # Integer erwartet, String gegeben
        with self.assertRaises(ValueError):
            validate_input("test", int)
    
    def test_format_data(self):
        """Test für Datenformatierung"""
        # String formatieren
        self.assertEqual(format_data("  test  "), "test")
        self.assertEqual(format_data("hello"), "hello")
        
        # Zahlen formatieren
        self.assertEqual(format_data(42), "42")
        self.assertEqual(format_data(3.14), "3.14")

class TestAlgorithms(unittest.TestCase):
    """Tests für Algorithmus-Funktionen"""
    
    def test_is_palindrome(self):
        """Test für Palindrom-Erkennung"""
        # Echte Palindrome
        self.assertTrue(is_palindrome("anna"))
        self.assertTrue(is_palindrome("Anna"))
        self.assertTrue(is_palindrome("racecar"))
        
        # Keine Palindrome
        self.assertFalse(is_palindrome("hello"))
        self.assertFalse(is_palindrome("Python"))
        
        # Spezialfälle
        self.assertTrue(is_palindrome(""))  # Leerer String
        self.assertTrue(is_palindrome("a"))  # Ein Zeichen
    
    def test_fibonacci(self):
        """Test für Fibonacci-Folge"""
        # Normale Fälle
        self.assertEqual(fibonacci(0), [])
        self.assertEqual(fibonacci(1), [0])
        self.assertEqual(fibonacci(2), [0, 1])
        self.assertEqual(fibonacci(5), [0, 1, 1, 2, 3])
        
        # Spezialfälle
        self.assertEqual(fibonacci(-1), [])
    
    def test_is_prime(self):
        """Test für Primzahl-Erkennung"""
        # Primzahlen
        self.assertTrue(is_prime(2))
        self.assertTrue(is_prime(3))
        self.assertTrue(is_prime(5))
        self.assertTrue(is_prime(7))
        
        # Keine Primzahlen
        self.assertFalse(is_prime(0))
        self.assertFalse(is_prime(1))
        self.assertFalse(is_prime(4))
        self.assertFalse(is_prime(6))

class TestExerciseScenarios(unittest.TestCase):
    """Tests für typische Übungsszenarien"""
    
    def test_string_manipulation(self):
        """Test für String-Manipulation (wie in Übung 1.4)"""
        text = "Python"
        
        # Groß-/Kleinschreibung
        self.assertEqual(text.upper(), "PYTHON")
        self.assertEqual(text.lower(), "python")
        
        # Länge
        self.assertEqual(len(text), 6)
        
        # Umkehrung
        self.assertEqual(text[::-1], "nohtyP")
    
    def test_list_operations(self):
        """Test für Listen-Operationen (wie in Übung 2.3)"""
        # Leere Liste erstellen
        einkaufsliste = []
        
        # Elemente hinzufügen
        einkaufsliste.append("Brot")
        einkaufsliste.append("Milch")
        self.assertEqual(len(einkaufsliste), 2)
        self.assertIn("Brot", einkaufsliste)
        
        # Element entfernen
        einkaufsliste.remove("Milch")
        self.assertEqual(len(einkaufsliste), 1)
        self.assertNotIn("Milch", einkaufsliste)

def run_all_tests():
    """Führt alle Tests aus und gibt eine Zusammenfassung aus"""
    print("🧪 Starte Python Lerneinheit Tests...\n")
    
    # Test Suite erstellen
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Alle Test-Klassen hinzufügen
    test_classes = [
        TestInputValidation,
        TestAlgorithms,
        TestExerciseScenarios
    ]
    
    for test_class in test_classes:
        tests = loader.loadTestsFromTestCase(test_class)
        suite.addTests(tests)
    
    # Tests ausführen
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Zusammenfassung ausgeben
    print(f"\n📊 Test-Zusammenfassung:")
    print(f"Durchgeführte Tests: {result.testsRun}")
    print(f"Fehlgeschlagen: {len(result.failures)}")
    print(f"Fehler: {len(result.errors)}")
    
    if result.wasSuccessful():
        print("✅ Alle Tests erfolgreich!")
    else:
        print("❌ Einige Tests sind fehlgeschlagen.")
    
    return result.wasSuccessful()

if __name__ == "__main__":
    print("🧪 Python Lerneinheit - Test Suite")
    print("="*50)
    
    print("Führe alle Tests aus...\n")
    success = run_all_tests()
    
    print("\n" + "="*50)
    if success:
        print("🎉 Alle Tests bestanden! Ihr Code funktioniert korrekt.")
    else:
        print("🔧 Einige Tests sind fehlgeschlagen. Überprüfen Sie Ihren Code.")
    
    # Exit-Code setzen für CI/CD
    sys.exit(0 if success else 1)