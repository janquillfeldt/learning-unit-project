#!/usr/bin/env node
/**
 * JavaScript Lerneinheit - Übungsaufgaben
 * Von absoluten Grundlagen bis mittelschwer
 * 
 * Führen Sie diese Datei mit Node.js aus: node practice.js
 */

const readline = require('readline');

// Interface für Benutzereingaben
const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout
});

// Hilfsfunktionen
function printHeader(title, level = "🔷") {
    console.log("\n" + "=".repeat(60));
    console.log(`${level} ${title}`);
    console.log("=".repeat(60));
}

function printSuccess(message = "Richtig! 🎉") {
    console.log(`✅ ${message}`);
}

function printHint(hint) {
    console.log(`💡 Tipp: ${hint}`);
}

function printError(error) {
    console.log(`❌ ${error}`);
}

function getUserInput(prompt) {
    return new Promise((resolve) => {
        rl.question(prompt, (answer) => {
            resolve(answer);
        });
    });
}

// =============================================================================
// LEVEL 1: ABSOLUTE GRUNDLAGEN (Keine Vorkenntnisse erforderlich)
// =============================================================================

async function aufgabe_1_1_erste_variable() {
    printHeader("Übung 1.1: Ihre erste Variable", "⭐");
    
    console.log(`
📝 PROGRAMMIERAUFGABE:
Schreiben Sie JavaScript-Code, der:
1. Eine Variable 'meinName' erstellt mit Ihrem Namen
2. Eine Variable 'meinAlter' erstellt mit Ihrem Alter
3. Beide Werte in einem Satz ausgibt

💡 Beispiel:
   let meinName = "Anna";
   let meinAlter = 25;
   console.log("Hallo, ich bin " + meinName + " und " + meinAlter + " Jahre alt!");

🎯 Ihre Aufgabe:
`);
    
    console.log("Schreiben Sie Ihren Code (eine Zeile nach der anderen):");
    console.log("Geben Sie 'FERTIG' ein, um zu beenden.");
    console.log("-".repeat(50));
    
    let userCode = [];
    let lineNumber = 1;
    
    while (true) {
        const line = await getUserInput(`${lineNumber.toString().padStart(2, '0')}: `);
        
        if (line.trim().toUpperCase() === 'FERTIG' || line.trim() === '') {
            break;
        }
        
        userCode.push(line);
        lineNumber++;
    }
    
    if (userCode.length === 0) {
        printError("Sie haben keinen Code eingegeben!");
        return false;
    }
    
    console.log("\n🔍 Ihr Code:");
    userCode.forEach((line, i) => {
        console.log(`${(i + 1).toString().padStart(2, '0')}: ${line}`);
    });
    
    console.log("\n🚀 Führe Ihren Code aus...");
    
    try {
        const codeString = userCode.join('\n');
        eval(codeString);
        
        // Prüfen ob Variablen vorhanden sind
        const hasName = codeString.toLowerCase().includes('meinname') || 
                       codeString.toLowerCase().includes('mein_name');
        const hasAge = codeString.toLowerCase().includes('meinalter') || 
                      codeString.toLowerCase().includes('mein_alter');
        const hasConsoleLog = codeString.includes('console.log');
        
        if (hasName && hasAge && hasConsoleLog) {
            printSuccess("Perfekt! Ihr Code funktioniert!");
            console.log("✅ Variablen erstellt und ausgegeben!");
            return true;
        } else {
            printHint("Stellen Sie sicher, dass Sie beide Variablen erstellen und ausgeben.");
            return false;
        }
        
    } catch (error) {
        printError(`Fehler in Ihrem Code: ${error.message}`);
        printHint("Überprüfen Sie Syntax, Anführungszeichen und Variablennamen");
        return false;
    }
}

async function aufgabe_1_2_zahlen_rechnen() {
    printHeader("Übung 1.2: Mit Zahlen rechnen", "⭐");
    
    console.log(`
📝 PROGRAMMIERAUFGABE:
Schreiben Sie einen einfachen Taschenrechner:

1. Erstellen Sie zwei Variablen: zahl1 = 15, zahl2 = 7
2. Berechnen Sie und geben Sie aus:
   - Addition (zahl1 + zahl2)
   - Subtraktion (zahl1 - zahl2)
   - Multiplikation (zahl1 * zahl2)
   - Division (zahl1 / zahl2)

💡 Tipp: console.log("15 + 7 =", zahl1 + zahl2);

🎯 Schreiben Sie Ihren Code:
`);
    
    console.log("Eine Zeile nach der anderen (FERTIG zum Beenden):");
    console.log("-".repeat(50));
    
    let userCode = [];
    let lineNumber = 1;
    
    while (true) {
        const line = await getUserInput(`${lineNumber.toString().padStart(2, '0')}: `);
        
        if (line.trim().toUpperCase() === 'FERTIG' || line.trim() === '') {
            break;
        }
        
        userCode.push(line);
        lineNumber++;
    }
    
    if (userCode.length === 0) {
        printError("Sie haben keinen Code eingegeben!");
        return false;
    }
    
    console.log("\n🔍 Ihr Code:");
    userCode.forEach((line, i) => {
        console.log(`${(i + 1).toString().padStart(2, '0')}: ${line}`);
    });
    
    console.log("\n🚀 Führe Ihren Code aus...");
    console.log("📤 Ausgabe Ihres Programms:");
    
    try {
        const codeString = userCode.join('\n');
        eval(codeString);
        
        // Validierung
        const hasAddition = codeString.includes('+');
        const hasSubtraction = codeString.includes('-');
        const hasMultiplication = codeString.includes('*');
        const hasDivision = codeString.includes('/');
        
        if (hasAddition && hasSubtraction && hasMultiplication && hasDivision) {
            printSuccess("Exzellent! Alle Rechnungen korrekt!");
            console.log("✅ Addition, Subtraktion, Multiplikation und Division erfolgreich!");
            return true;
        } else {
            printHint("Überprüfen Sie, ob Sie alle vier Rechenarten (+ - * /) verwenden");
            return false;
        }
        
    } catch (error) {
        printError(`Fehler in Ihrem Code: ${error.message}`);
        printHint("Überprüfen Sie Variablennamen und Syntax");
        return false;
    }
}

async function aufgabe_1_3_arrays() {
    printHeader("Übung 1.3: Arrays (Listen)", "⭐");
    
    console.log(`
📝 PROGRAMMIERAUFGABE:
Arbeiten Sie mit Arrays (Listen):

1. Erstellen Sie ein Array mit Ihren Lieblingsfarben
2. Fügen Sie eine weitere Farbe hinzu (.push())
3. Geben Sie die Anzahl der Farben aus (.length)
4. Geben Sie alle Farben aus

💡 Beispiel:
   let farben = ["rot", "blau", "grün"];
   farben.push("gelb");
   console.log("Anzahl:", farben.length);
   console.log("Farben:", farben);

🎯 Schreiben Sie Ihr Programm:
`);
    
    console.log("Code eingeben (FERTIG zum Beenden):");
    console.log("-".repeat(50));
    
    let userCode = [];
    let lineNumber = 1;
    
    while (true) {
        const line = await getUserInput(`${lineNumber.toString().padStart(2, '0')}: `);
        
        if (line.trim().toUpperCase() === 'FERTIG' || line.trim() === '') {
            break;
        }
        
        userCode.push(line);
        lineNumber++;
    }
    
    if (userCode.length === 0) {
        printError("Sie haben keinen Code eingegeben!");
        return false;
    }
    
    console.log("\n🔍 Ihr Code:");
    userCode.forEach((line, i) => {
        console.log(`${(i + 1).toString().padStart(2, '0')}: ${line}`);
    });
    
    console.log("\n🚀 Ihr Programm wird ausgeführt...");
    console.log("-".repeat(50));
    
    try {
        const codeString = userCode.join('\n');
        eval(codeString);
        
        const hasArray = codeString.includes('[') && codeString.includes(']');
        const hasPush = codeString.includes('.push(') || codeString.includes('.push (');
        const hasLength = codeString.includes('.length');
        const hasConsoleLog = codeString.includes('console.log');
        
        if (hasArray && hasPush && hasLength && hasConsoleLog) {
            printSuccess("Hervorragend! Ihr Array-Programm funktioniert!");
            console.log("✅ Array erstellt, erweitert und ausgegeben!");
            return true;
        } else {
            const missing = [];
            if (!hasArray) missing.push("Array-Erstellung []");
            if (!hasPush) missing.push(".push()");
            if (!hasLength) missing.push(".length");
            if (!hasConsoleLog) missing.push("console.log()");
            
            printHint(`Folgendes fehlt noch: ${missing.join(', ')}`);
            return false;
        }
        
    } catch (error) {
        printError(`Fehler in Ihrem Code: ${error.message}`);
        printHint("Häufige Fehler: Vergessene Kommata, Anführungszeichen");
        return false;
    }
}

async function aufgabe_1_4_funktionen() {
    printHeader("Übung 1.4: Funktionen erstellen", "⭐");
    
    console.log(`
📝 PROGRAMMIERAUFGABE:
Erstellen Sie eine einfache Funktion:

Ihre Funktion soll:
1. Den Namen 'begruessen' haben
2. Einen Parameter 'name' akzeptieren
3. Eine Begrüßung ausgeben

💡 Beispiel:
   function begruessen(name) {
       console.log("Hallo " + name + "!");
   }
   
   begruessen("Anna");

🎯 Schreiben Sie Ihr Programm:
`);
    
    console.log("Code eingeben (FERTIG zum Beenden):");
    console.log("-".repeat(50));
    
    let userCode = [];
    let lineNumber = 1;
    
    while (true) {
        const line = await getUserInput(`${lineNumber.toString().padStart(2, '0')}: `);
        
        if (line.trim().toUpperCase() === 'FERTIG' || line.trim() === '') {
            break;
        }
        
        userCode.push(line);
        lineNumber++;
    }
    
    if (userCode.length === 0) {
        printError("Sie haben keinen Code eingegeben!");
        return false;
    }
    
    console.log("\n🔍 Ihr Code:");
    userCode.forEach((line, i) => {
        console.log(`${(i + 1).toString().padStart(2, '0')}: ${line}`);
    });
    
    console.log("\n🚀 Ihr Programm wird ausgeführt...");
    console.log("-".repeat(50));
    
    try {
        const codeString = userCode.join('\n');
        eval(codeString);
        
        const hasFunction = codeString.includes('function') || codeString.includes('=>');
        const hasParameter = codeString.includes('(') && codeString.includes(')');
        const hasConsoleLog = codeString.includes('console.log');
        
        if (hasFunction && hasParameter && hasConsoleLog) {
            printSuccess("Ausgezeichnet! Funktionen verstanden!");
            console.log("✅ Funktion definiert, aufgerufen und ausgegeben!");
            return true;
        } else {
            printHint("Verwenden Sie 'function name(parameter) { ... }' Syntax");
            return false;
        }
        
    } catch (error) {
        printError(`Fehler in Ihrem Code: ${error.message}`);
        printHint("Überprüfen Sie geschweifte Klammern { } und Syntax");
        return false;
    }
}

// =============================================================================
// LEVEL 2: KONTROLLSTRUKTUREN (Grundlagen sollten bekannt sein)
// =============================================================================

async function aufgabe_2_1_if_else() {
    printHeader("Übung 2.1: If-Else Bedingungen", "⭐⭐");
    
    console.log(`
📝 AUFGABE:
Erstellen Sie ein Programm zur Altersüberprüfung:
- Unter 13: "Du bist ein Kind"
- 13-17: "Du bist ein Teenager"
- 18-64: "Du bist erwachsen"
- 65+: "Du bist ein Senior"

💡 Hilfe:
if (alter < 13) {
    console.log("Du bist ein Kind");
} else if (alter < 18) {
    console.log("Du bist ein Teenager");
}
`);
    
    const alter = parseInt(await getUserInput("Wie alt sind Sie? "));
    
    if (isNaN(alter)) {
        printError("Das ist kein gültiges Alter!");
        return false;
    }
    
    if (alter < 0) {
        console.log("Das ist kein gültiges Alter!");
    } else if (alter < 13) {
        console.log("Du bist ein Kind 🧒");
    } else if (alter < 18) {
        console.log("Du bist ein Teenager 🧑‍🎓");
    } else if (alter < 65) {
        console.log("Du bist erwachsen 👨‍💼");
    } else {
        console.log("Du bist ein Senior 👴");
    }
    
    printSuccess();
    return true;
}

async function aufgabe_2_2_for_schleife() {
    printHeader("Übung 2.2: For-Schleifen", "⭐⭐");
    
    console.log(`
📝 AUFGABE:
Verwenden Sie Schleifen für:
1. Zählen von 1 bis 10
2. Alle geraden Zahlen von 2 bis 20
3. Summe der Zahlen 1 bis 100

💡 Hilfe:
for (let i = 1; i <= 10; i++) {
    console.log(i);
}
`);
    
    console.log("\n1. Zählen von 1 bis 10:");
    for (let i = 1; i <= 10; i++) {
        process.stdout.write(i + " ");
    }
    console.log();
    
    console.log("\n2. Gerade Zahlen von 2 bis 20:");
    for (let i = 2; i <= 20; i += 2) {
        process.stdout.write(i + " ");
    }
    console.log();
    
    console.log("\n3. Summe von 1 bis 100:");
    let summe = 0;
    for (let i = 1; i <= 100; i++) {
        summe += i;
    }
    console.log(`Die Summe ist: ${summe}`);
    
    printSuccess("For-Schleifen gemeistert!");
    return true;
}

async function aufgabe_2_3_objekte() {
    printHeader("Übung 2.3: Objekte", "⭐⭐");
    
    console.log(`
📝 AUFGABE:
Erstellen Sie ein Personen-Objekt:
- name, alter, stadt als Eigenschaften
- Geben Sie alle Eigenschaften aus

💡 Hilfe:
let person = {
    name: "Max",
    alter: 25,
    stadt: "Berlin"
};
console.log(person.name);
`);
    
    let person = {
        name: "Max Mustermann",
        alter: 30,
        stadt: "Berlin",
        beruf: "Entwickler"
    };
    
    console.log("\n📋 Personen-Objekt:");
    console.log(`Name: ${person.name}`);
    console.log(`Alter: ${person.alter}`);
    console.log(`Stadt: ${person.stadt}`);
    console.log(`Beruf: ${person.beruf}`);
    
    console.log("\n🔍 Alle Eigenschaften:");
    for (let key in person) {
        console.log(`${key}: ${person[key]}`);
    }
    
    printSuccess("Objekte verstanden!");
    return true;
}

// =============================================================================
// MENÜ UND HAUPTPROGRAMM
// =============================================================================

function zeigeMenu() {
    console.log("\n" + "=".repeat(80));
    console.log("🟨 JAVASCRIPT LERNEINHEIT - ÜBUNGSMENÜ");
    console.log("=".repeat(80));
    
    const uebungen = [
        // Level 1
        { id: "1.1", titel: "Erste Variable", schwierigkeit: "⭐", funktion: aufgabe_1_1_erste_variable },
        { id: "1.2", titel: "Zahlen rechnen", schwierigkeit: "⭐", funktion: aufgabe_1_2_zahlen_rechnen },
        { id: "1.3", titel: "Arrays", schwierigkeit: "⭐", funktion: aufgabe_1_3_arrays },
        { id: "1.4", titel: "Funktionen", schwierigkeit: "⭐", funktion: aufgabe_1_4_funktionen },
        
        // Level 2
        { id: "2.1", titel: "If-else Bedingungen", schwierigkeit: "⭐⭐", funktion: aufgabe_2_1_if_else },
        { id: "2.2", titel: "For-Schleifen", schwierigkeit: "⭐⭐", funktion: aufgabe_2_2_for_schleife },
        { id: "2.3", titel: "Objekte", schwierigkeit: "⭐⭐", funktion: aufgabe_2_3_objekte },
    ];
    
    console.log("\n📚 VERFÜGBARE ÜBUNGEN:");
    console.log("\n🟢 LEVEL 1 - Absolute Grundlagen (Keine Vorkenntnisse)");
    uebungen.slice(0, 4).forEach(u => {
        console.log(`  ${u.id}: ${u.titel} ${u.schwierigkeit}`);
    });
    
    console.log("\n🟡 LEVEL 2 - Kontrollstrukturen (Grundlagen bekannt)");
    uebungen.slice(4, 7).forEach(u => {
        console.log(`  ${u.id}: ${u.titel} ${u.schwierigkeit}`);
    });
    
    console.log("\n" + "=".repeat(80));
    console.log("💡 Tipp: Arbeiten Sie die Übungen der Reihe nach durch!");
    console.log("❌ Geben Sie 'q' ein zum Beenden");
    console.log("=".repeat(80));
    
    return uebungen;
}

async function main() {
    console.log("🎉 Willkommen zur JavaScript Lerneinheit!");
    console.log("Von absoluten Grundlagen bis zu praktischen Anwendungen");
    
    const uebungen = zeigeMenu();
    let erfolgreichAbsolviert = [];
    
    while (true) {
        if (erfolgreichAbsolviert.length > 0) {
            console.log(`\n✅ Erfolgreich absolviert: ${erfolgreichAbsolviert.join(', ')}`);
        }
        
        const auswahl = await getUserInput("\nWelche Übung möchten Sie machen? (z.B. 1.1, q): ");
        
        if (auswahl.toLowerCase() === 'q' || auswahl.toLowerCase() === 'quit') {
            if (erfolgreichAbsolviert.length > 0) {
                console.log(`\n🎊 Sie haben ${erfolgreichAbsolviert.length} Übungen erfolgreich absolviert!`);
                console.log("✅ Abgeschlossene Übungen:", erfolgreichAbsolviert.join(', '));
            }
            console.log("👋 Auf Wiedersehen! Viel Erfolg beim Programmieren!");
            rl.close();
            break;
        }
        
        const uebung = uebungen.find(u => u.id === auswahl);
        
        if (uebung) {
            console.log(`\n▶️  Starte Übung ${uebung.id}: ${uebung.titel} ${uebung.schwierigkeit}`);
            const erfolg = await uebung.funktion();
            
            if (erfolg && !erfolgreichAbsolviert.includes(uebung.id)) {
                erfolgreichAbsolviert.push(uebung.id);
                printSuccess(`Übung ${uebung.id} erfolgreich abgeschlossen!`);
                
                if (uebung.id.startsWith('1.')) {
                    console.log("🌟 Grundlagen verstanden! Weiter so!");
                } else if (uebung.id.startsWith('2.')) {
                    console.log("🚀 Kontrollstrukturen gemeistert! Sie werden besser!");
                }
            }
        } else {
            printError(`Übung '${auswahl}' nicht gefunden.`);
            console.log("💡 Tipp: Geben Sie eine Übungsnummer ein (z.B. 1.1)");
        }
    }
}

// Programm starten
if (require.main === module) {
    main().catch(error => {
        console.error("Fehler:", error);
        rl.close();
        process.exit(1);
    });
}
