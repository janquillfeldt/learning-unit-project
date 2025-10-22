#!/usr/bin/env node
/**
 * JavaScript Lerneinheit - Hauptmenü
 * Startet die Übungen und verwaltet Fortschritt
 */

const { spawn } = require('child_process');
const path = require('path');
const readline = require('readline');

const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout
});

function printHeader() {
    console.clear();
    console.log("╔" + "═".repeat(78) + "╗");
    console.log("║" + " ".repeat(20) + "🟨 JAVASCRIPT LERNEINHEIT" + " ".repeat(33) + "║");
    console.log("║" + " ".repeat(14) + "Von Grundlagen bis Fortgeschritten" + " ".repeat(30) + "║");
    console.log("╚" + "═".repeat(78) + "╝");
}

function showMenu() {
    console.log("\n📚 ÜBUNGSBEREICH:");
    console.log("  1️⃣  JavaScript Übungen starten");
    console.log("  2️⃣  Info über JavaScript");
    console.log("  3️⃣  Beenden");
    console.log("\n" + "─".repeat(80));
}

function showInfo() {
    console.log("\n" + "═".repeat(80));
    console.log("ℹ️  ÜBER JAVASCRIPT");
    console.log("═".repeat(80));
    console.log(`
JavaScript ist eine der wichtigsten Programmiersprachen der Welt!

🌟 Warum JavaScript lernen?
  • Läuft in jedem Browser (Frontend-Entwicklung)
  • Server-Entwicklung mit Node.js (Backend)
  • Mobile Apps mit React Native
  • Desktop-Apps mit Electron
  • Sehr gefragt auf dem Arbeitsmarkt

📖 Was lernen Sie hier?
  🟢 Level 1: Absolute Grundlagen
     - Variablen und Datentypen
     - Zahlen und Strings
     - Arrays und Funktionen
  
  🟡 Level 2: Kontrollstrukturen
     - If-Else Bedingungen
     - Schleifen (for, while)
     - Objekte

💡 Tipp: Arbeiten Sie die Übungen der Reihe nach durch!
         Jede Übung baut auf der vorherigen auf.

📚 Weiterführende Ressourcen:
  • https://developer.mozilla.org/de/docs/Web/JavaScript
  • https://javascript.info/
  • https://www.w3schools.com/js/
`);
    console.log("═".repeat(80));
}

function startExercises() {
    console.log("\n🚀 Starte JavaScript Übungen...\n");
    
    const exercisePath = path.join(__dirname, 'exercises', 'practice.js');
    
    const child = spawn('node', [exercisePath], {
        stdio: 'inherit'
    });
    
    child.on('close', (code) => {
        console.log(`\n📊 Übungen beendet (Code: ${code})`);
        promptUser();
    });
    
    child.on('error', (error) => {
        console.error(`❌ Fehler beim Starten: ${error.message}`);
        console.log("\n💡 Stellen Sie sicher, dass Node.js installiert ist:");
        console.log("   sudo apt install nodejs");
        promptUser();
    });
}

function promptUser() {
    setTimeout(() => {
        rl.question('\n➜ Ihre Auswahl (1-3): ', (answer) => {
            const choice = answer.trim();
            
            switch(choice) {
                case '1':
                    startExercises();
                    break;
                case '2':
                    showInfo();
                    promptUser();
                    break;
                case '3':
                    console.log("\n👋 Auf Wiedersehen! Viel Erfolg beim Lernen!");
                    rl.close();
                    process.exit(0);
                    break;
                default:
                    console.log("❌ Ungültige Auswahl. Bitte wählen Sie 1, 2 oder 3.");
                    promptUser();
            }
        });
    }, 100);
}

// Hauptprogramm
function main() {
    printHeader();
    showMenu();
    promptUser();
}

main();
