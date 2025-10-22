# 🟨 JavaScript Grundlagen - Komplette Einführung

## 📚 Inhaltsverzeichnis
1. [Was ist JavaScript?](#was-ist-javascript)
2. [Erste Schritte](#erste-schritte)
3. [Variablen und Datentypen](#variablen-und-datentypen)
4. [Operatoren](#operatoren)
5. [Kontrollstrukturen](#kontrollstrukturen)
6. [Funktionen](#funktionen)
7. [Arrays und Objekte](#arrays-und-objekte)
8. [DOM-Manipulation](#dom-manipulation)
9. [Praktische Beispiele](#praktische-beispiele)

---

## Was ist JavaScript?

JavaScript ist die **Programmiersprache des Webs**. Sie macht Webseiten interaktiv und dynamisch.

### 🌟 Warum JavaScript lernen?

- ✅ **Läuft überall** - Browser, Server (Node.js), Mobile Apps
- ✅ **Vielseitig** - Frontend, Backend, Desktop, Mobile
- ✅ **Große Community** - Millionen von Entwicklern
- ✅ **Modern** - Ständig weiterentwickelt (ES6+)
- ✅ **Gefragt** - #1 Sprache auf GitHub

### 💼 Einsatzgebiete

- 🌐 **Frontend-Entwicklung** - React, Vue, Angular
- 🖥️ **Backend-Entwicklung** - Node.js, Express
- 📱 **Mobile Apps** - React Native, Ionic
- 🎮 **Spieleentwicklung** - Phaser, Three.js
- 🖥️ **Desktop-Apps** - Electron (VS Code, Discord)
- 🤖 **IoT** - Johnny-Five

### ⚡ JavaScript vs. Java

**WICHTIG:** JavaScript ≠ Java! Komplett unterschiedliche Sprachen!

---

## Erste Schritte

### Wo läuft JavaScript?

1. **Im Browser** (Console öffnen: F12 → Console)
2. **Mit Node.js** (Terminal: `node datei.js`)
3. **In HTML-Dateien** (mit `<script>` Tag)

### Ihr erstes JavaScript-Programm

```javascript
console.log("Hallo Welt!");
```

**Ausgabe in der Console:**
```
Hallo Welt!
```

### JavaScript in HTML einbinden

```html
<!DOCTYPE html>
<html>
<head>
    <title>Meine erste Seite</title>
</head>
<body>
    <h1>JavaScript Test</h1>
    
    <script>
        console.log("JavaScript läuft!");
        alert("Hallo von JavaScript!");
    </script>
</body>
</html>
```

### Node.js verwenden

```bash
# JavaScript-Datei erstellen
echo 'console.log("Hallo Node.js!");' > test.js

# Ausführen
node test.js
```

---

## Variablen und Datentypen

### Variablen deklarieren

JavaScript hat **3 Wege** Variablen zu deklarieren:

```javascript
// let - Modern, Block-Scope, veränderbar
let name = "Anna";
let alter = 25;

// const - Modern, Block-Scope, NICHT veränderbar
const pi = 3.14159;
const land = "Deutschland";

// var - Alt, Function-Scope (nicht empfohlen!)
var altesBeispiel = "Nutzen Sie let/const stattdessen";
```

**💡 Regel:** Verwenden Sie `const` standardmäßig, nur `let` wenn Sie den Wert ändern müssen!

```javascript
// RICHTIG:
const name = "Max";
let punkte = 0;
punkte = punkte + 10;  // OK, let ist veränderbar

// FALSCH:
const alter = 25;
alter = 26;  // TypeError: Assignment to constant variable
```

### 📦 Datentypen

#### 1️⃣ String (Text)

```javascript
// Strings mit ', " oder `
let vorname = 'Max';
let nachname = "Mustermann";

// Template Literals (moderne Art)
let vollname = `${vorname} ${nachname}`;
console.log(vollname);  // Max Mustermann

// Mehrzeilige Strings
let gedicht = `
    Rosen sind rot,
    Veilchen sind blau,
    JavaScript ist toll,
    und das weißt du genau!
`;

// String-Methoden
let text = "Hallo Welt";
console.log(text.length);           // 10
console.log(text.toUpperCase());    // HALLO WELT
console.log(text.toLowerCase());    // hallo welt
console.log(text.includes("Welt")); // true
console.log(text.replace("Hallo", "Guten Tag"));  // Guten Tag Welt
console.log(text.split(" "));       // ["Hallo", "Welt"]
```

#### 2️⃣ Number (Zahlen)

```javascript
// JavaScript hat nur einen Zahlentyp!
let ganzzahl = 42;
let kommazahl = 3.14;
let negativ = -17;
let wissenschaftlich = 2.5e6;  // 2500000

// Rechnen
let summe = 10 + 5;           // 15
let differenz = 10 - 5;       // 5
let produkt = 10 * 5;         // 50
let quotient = 10 / 5;        // 2
let rest = 10 % 3;            // 1 (Modulo)
let potenz = 2 ** 3;          // 8

// Spezielle Werte
console.log(1 / 0);           // Infinity
console.log(-1 / 0);          // -Infinity
console.log("abc" * 2);       // NaN (Not a Number)

// Math-Objekt
console.log(Math.PI);         // 3.141592653589793
console.log(Math.round(3.7)); // 4
console.log(Math.floor(3.7)); // 3
console.log(Math.ceil(3.1));  // 4
console.log(Math.random());   // Zufallszahl 0-1
console.log(Math.max(1, 5, 3)); // 5
console.log(Math.min(1, 5, 3)); // 1
```

#### 3️⃣ Boolean (Wahrheitswert)

```javascript
let istWahr = true;
let istFalsch = false;

// Vergleiche ergeben Boolean
console.log(5 > 3);           // true
console.log(10 === 10);       // true
console.log("Hallo" === "hallo");  // false (Groß-/Kleinschreibung!)
```

#### 4️⃣ Undefined & Null

```javascript
let nichtDefiniert;           // undefined
let leer = null;              // null (bewusst leer)

console.log(typeof undefined); // "undefined"
console.log(typeof null);      // "object" (JavaScript-Bug!)
```

### 🔍 Typ prüfen und konvertieren

```javascript
// typeof - Typ prüfen
console.log(typeof "Hallo");  // "string"
console.log(typeof 42);       // "number"
console.log(typeof true);     // "boolean"

// Konvertierung zu String
let zahl = 42;
let text = String(zahl);      // "42"
let text2 = zahl.toString();  // "42"
let text3 = `${zahl}`;        // "42" (Template Literal)

// Konvertierung zu Number
let str = "123";
let num = Number(str);        // 123
let num2 = parseInt(str);     // 123
let num3 = parseFloat("3.14"); // 3.14

// Konvertierung zu Boolean
console.log(Boolean(1));      // true
console.log(Boolean(0));      // false
console.log(Boolean(""));     // false
console.log(Boolean("Hallo")); // true
```

---

## Operatoren

### Arithmetische Operatoren

```javascript
let a = 10;
let b = 3;

console.log(a + b);   // 13  Addition
console.log(a - b);   // 7   Subtraktion
console.log(a * b);   // 30  Multiplikation
console.log(a / b);   // 3.333... Division
console.log(a % b);   // 1   Modulo (Rest)
console.log(a ** b);  // 1000 Potenz

// Inkrement/Dekrement
let x = 5;
x++;        // x = 6 (x = x + 1)
x--;        // x = 5 (x = x - 1)
++x;        // x = 6 (Pre-Inkrement)
```

### Vergleichsoperatoren

```javascript
// == vs === (WICHTIG!)
console.log(5 == "5");    // true  (nur Wert, Typ egal)
console.log(5 === "5");   // false (Wert UND Typ)

// Immer === verwenden! (strict equality)
console.log(5 === 5);     // true
console.log(5 !== "5");   // true (strict not equal)

// Weitere Vergleiche
console.log(10 > 5);      // true
console.log(10 < 5);      // false
console.log(10 >= 10);    // true
console.log(5 <= 3);      // false
```

### Logische Operatoren

```javascript
// AND (&&) - Beide müssen true sein
console.log(true && true);   // true
console.log(true && false);  // false

// OR (||) - Mindestens einer muss true sein
console.log(true || false);  // true
console.log(false || false); // false

// NOT (!) - Invertiert
console.log(!true);          // false
console.log(!false);         // true

// Praktisch:
let alter = 20;
let hatAusweis = true;

if (alter >= 18 && hatAusweis) {
    console.log("Einlass gewährt!");
}
```

### Zuweisungsoperatoren

```javascript
let x = 5;

x += 3;    // x = x + 3  → x ist 8
x -= 2;    // x = x - 2  → x ist 6
x *= 4;    // x = x * 4  → x ist 24
x /= 3;    // x = x / 3  → x ist 8
x %= 3;    // x = x % 3  → x ist 2
```

---

## Kontrollstrukturen

### If-Else Bedingungen

```javascript
// Einfaches If
let alter = 18;
if (alter >= 18) {
    console.log("Volljährig");
}

// If-Else
if (alter >= 18) {
    console.log("Volljährig");
} else {
    console.log("Minderjährig");
}

// If-Else If-Else
let note = 85;

if (note >= 90) {
    console.log("Sehr gut!");
} else if (note >= 75) {
    console.log("Gut!");
} else if (note >= 60) {
    console.log("Befriedigend");
} else {
    console.log("Durchgefallen");
}

// Ternärer Operator (Kurzform)
let status = (alter >= 18) ? "Erwachsen" : "Kind";
console.log(status);
```

### Switch-Case

```javascript
let tag = "Montag";

switch (tag) {
    case "Montag":
        console.log("Start der Woche");
        break;
    case "Freitag":
        console.log("Fast Wochenende!");
        break;
    case "Samstag":
    case "Sonntag":
        console.log("Wochenende! 🎉");
        break;
    default:
        console.log("Ein normaler Tag");
}
```

### For-Schleifen

```javascript
// Klassische For-Schleife
for (let i = 0; i < 5; i++) {
    console.log(i);  // 0, 1, 2, 3, 4
}

// For-Schleife mit Schritten
for (let i = 0; i < 10; i += 2) {
    console.log(i);  // 0, 2, 4, 6, 8
}

// Rückwärts zählen
for (let i = 5; i > 0; i--) {
    console.log(i);  // 5, 4, 3, 2, 1
}

// For...of (über Arrays)
let fruechte = ["Apfel", "Banane", "Orange"];
for (let frucht of fruechte) {
    console.log(frucht);
}

// For...in (über Objekt-Keys)
let person = { name: "Anna", alter: 25 };
for (let key in person) {
    console.log(`${key}: ${person[key]}`);
}
```

### While-Schleifen

```javascript
// While-Schleife
let i = 0;
while (i < 5) {
    console.log(i);
    i++;
}

// Do-While (wird mindestens einmal ausgeführt)
let j = 0;
do {
    console.log(j);
    j++;
} while (j < 5);

// Mit Break
let zahl = 0;
while (true) {
    if (zahl >= 5) break;
    console.log(zahl);
    zahl++;
}

// Mit Continue
for (let i = 0; i < 10; i++) {
    if (i % 2 === 0) continue;  // Gerade überspringen
    console.log(i);  // Nur ungerade: 1, 3, 5, 7, 9
}
```

---

## Funktionen

### Funktionen deklarieren

```javascript
// Function Declaration (klassisch)
function begruessen() {
    console.log("Hallo!");
}

begruessen();  // Hallo!

// Function Expression
const sagHallo = function() {
    console.log("Hallo!");
};

sagHallo();  // Hallo!

// Arrow Function (modern, ES6+)
const gruesse = () => {
    console.log("Hallo!");
};

gruesse();  // Hallo!
```

### Parameter und Return

```javascript
// Mit Parametern
function begruessen(name) {
    console.log(`Hallo ${name}!`);
}

begruessen("Anna");  // Hallo Anna!

// Mit Return
function addieren(a, b) {
    return a + b;
}

let summe = addieren(5, 3);
console.log(summe);  // 8

// Arrow Function mit Return
const multiplizieren = (a, b) => a * b;  // Implizites Return
console.log(multiplizieren(4, 5));  // 20

// Mehrere Parameter
const berechne = (a, b, operator) => {
    switch(operator) {
        case '+': return a + b;
        case '-': return a - b;
        case '*': return a * b;
        case '/': return a / b;
        default: return 0;
    }
};

console.log(berechne(10, 5, '+'));  // 15
```

### Default-Parameter

```javascript
function begruessen(name = "Gast", anrede = "Hallo") {
    console.log(`${anrede} ${name}!`);
}

begruessen();                    // Hallo Gast!
begruessen("Anna");              // Hallo Anna!
begruessen("Bob", "Guten Tag");  // Guten Tag Bob!
```

### Praktisches Beispiel

```javascript
// Primzahl-Prüfung
function istPrimzahl(zahl) {
    if (zahl < 2) return false;
    
    for (let i = 2; i <= Math.sqrt(zahl); i++) {
        if (zahl % i === 0) return false;
    }
    
    return true;
}

console.log(istPrimzahl(7));   // true
console.log(istPrimzahl(10));  // false
```

---

## Arrays und Objekte

### Arrays

```javascript
// Array erstellen
let fruechte = ["Apfel", "Banane", "Orange"];
let zahlen = [1, 2, 3, 4, 5];
let gemischt = [1, "Text", true, { name: "Max" }];

// Zugriff
console.log(fruechte[0]);     // Apfel
console.log(fruechte.length); // 3

// Array verändern
fruechte.push("Mango");        // Am Ende hinzufügen
fruechte.pop();                // Letztes entfernen
fruechte.unshift("Erdbeere");  // Am Anfang hinzufügen
fruechte.shift();              // Erstes entfernen

// Array-Methoden
let zahlen = [1, 2, 3, 4, 5];

// forEach - Jedes Element durchgehen
zahlen.forEach(zahl => {
    console.log(zahl * 2);  // 2, 4, 6, 8, 10
});

// map - Neues Array erstellen
let verdoppelt = zahlen.map(zahl => zahl * 2);
console.log(verdoppelt);  // [2, 4, 6, 8, 10]

// filter - Array filtern
let gerade = zahlen.filter(zahl => zahl % 2 === 0);
console.log(gerade);  // [2, 4]

// find - Erstes Element finden
let gefunden = zahlen.find(zahl => zahl > 3);
console.log(gefunden);  // 4

// reduce - Zu einem Wert reduzieren
let summe = zahlen.reduce((acc, zahl) => acc + zahl, 0);
console.log(summe);  // 15

// Weitere nützliche Methoden
console.log(zahlen.includes(3));     // true
console.log(zahlen.indexOf(3));      // 2
console.log(zahlen.join(", "));      // "1, 2, 3, 4, 5"
console.log(zahlen.slice(1, 3));     // [2, 3]
console.log(zahlen.reverse());       // [5, 4, 3, 2, 1]
```

### Objekte

```javascript
// Objekt erstellen
let person = {
    name: "Anna",
    alter: 25,
    stadt: "Berlin",
    beruf: "Entwicklerin",
    hobbies: ["Lesen", "Coding", "Sport"]
};

// Zugriff
console.log(person.name);        // Anna
console.log(person["alter"]);    // 25

// Werte ändern
person.alter = 26;
person.email = "anna@example.com";  // Neuen Key hinzufügen

// Methoden in Objekten
let rechner = {
    marke: "TI-84",
    addieren: function(a, b) {
        return a + b;
    },
    // Moderne Kurzform
    subtrahieren(a, b) {
        return a - b;
    }
};

console.log(rechner.addieren(5, 3));  // 8

// Objekt durchlaufen
for (let key in person) {
    console.log(`${key}: ${person[key]}`);
}

// Object-Methoden
console.log(Object.keys(person));    // Array aller Keys
console.log(Object.values(person));  // Array aller Values
console.log(Object.entries(person)); // Array von [key, value] Paaren

// Destructuring (modern)
let { name, alter } = person;
console.log(name);   // Anna
console.log(alter);  // 25
```

---

## DOM-Manipulation

### HTML-Elemente auswählen

```javascript
// Element mit ID
let titel = document.getElementById("titel");

// Elemente mit Klasse
let buttons = document.getElementsByClassName("btn");

// Elemente mit Tag
let paragraphen = document.getElementsByTagName("p");

// Query Selector (modern, flexibel)
let element = document.querySelector("#titel");        // Erstes mit ID
let alle = document.querySelectorAll(".btn");          // Alle mit Klasse
```

### Inhalt ändern

```javascript
// Text ändern
let h1 = document.querySelector("h1");
h1.textContent = "Neuer Titel";
h1.innerHTML = "<strong>Fetter Titel</strong>";

// Attribute ändern
let bild = document.querySelector("img");
bild.src = "neues-bild.jpg";
bild.alt = "Beschreibung";

// Styles ändern
let box = document.querySelector(".box");
box.style.color = "red";
box.style.backgroundColor = "yellow";
box.style.fontSize = "20px";

// Klassen hinzufügen/entfernen
box.classList.add("aktiv");
box.classList.remove("inaktiv");
box.classList.toggle("highlight");  // An/Aus
```

### Events (Ereignisse)

```javascript
// Click-Event
let button = document.querySelector("#meinButton");

button.addEventListener("click", function() {
    console.log("Button geklickt!");
});

// Mit Arrow Function
button.addEventListener("click", () => {
    alert("Hallo!");
});

// Verschiedene Events
let input = document.querySelector("#eingabe");

input.addEventListener("focus", () => console.log("Fokussiert"));
input.addEventListener("blur", () => console.log("Fokus verloren"));
input.addEventListener("keyup", (e) => {
    console.log("Getippt:", e.key);
});

// Form-Submit
let form = document.querySelector("form");
form.addEventListener("submit", (e) => {
    e.preventDefault();  // Verhindert Seiten-Reload
    console.log("Formular abgeschickt!");
});
```

### Elemente erstellen

```javascript
// Neues Element erstellen
let neuerParagraph = document.createElement("p");
neuerParagraph.textContent = "Ich bin neu!";
neuerParagraph.classList.add("highlight");

// Zum DOM hinzufügen
let container = document.querySelector("#container");
container.appendChild(neuerParagraph);

// Element entfernen
neuerParagraph.remove();
```

---

## Praktische Beispiele

### Beispiel 1: Interaktiver Zähler

```html
<!DOCTYPE html>
<html>
<head>
    <title>Zähler</title>
    <style>
        .counter { font-size: 48px; text-align: center; }
        button { font-size: 20px; margin: 10px; padding: 10px 20px; }
    </style>
</head>
<body>
    <div class="counter" id="zaehler">0</div>
    <button id="plus">+</button>
    <button id="minus">-</button>
    <button id="reset">Reset</button>

    <script>
        let zaehler = 0;
        const anzeige = document.getElementById("zaehler");
        
        document.getElementById("plus").addEventListener("click", () => {
            zaehler++;
            anzeige.textContent = zaehler;
        });
        
        document.getElementById("minus").addEventListener("click", () => {
            zaehler--;
            anzeige.textContent = zaehler;
        });
        
        document.getElementById("reset").addEventListener("click", () => {
            zaehler = 0;
            anzeige.textContent = zaehler;
        });
    </script>
</body>
</html>
```

### Beispiel 2: Todo-Liste

```html
<!DOCTYPE html>
<html>
<head>
    <title>Todo-Liste</title>
</head>
<body>
    <h1>Meine Aufgaben</h1>
    <input type="text" id="neueAufgabe" placeholder="Neue Aufgabe...">
    <button id="hinzufuegen">Hinzufügen</button>
    <ul id="liste"></ul>

    <script>
        const input = document.getElementById("neueAufgabe");
        const button = document.getElementById("hinzufuegen");
        const liste = document.getElementById("liste");
        
        button.addEventListener("click", aufgabeHinzufuegen);
        input.addEventListener("keypress", (e) => {
            if (e.key === "Enter") aufgabeHinzufuegen();
        });
        
        function aufgabeHinzufuegen() {
            const text = input.value.trim();
            if (text === "") return;
            
            const li = document.createElement("li");
            li.textContent = text;
            
            const loeschBtn = document.createElement("button");
            loeschBtn.textContent = "❌";
            loeschBtn.addEventListener("click", () => li.remove());
            
            li.appendChild(loeschBtn);
            liste.appendChild(li);
            
            input.value = "";
            input.focus();
        }
    </script>
</body>
</html>
```

### Beispiel 3: Einfaches Quiz

```javascript
const quiz = [
    {
        frage: "Welche Farbe hat der Himmel?",
        antworten: ["Rot", "Blau", "Grün"],
        richtig: 1
    },
    {
        frage: "Wie viele Tage hat eine Woche?",
        antworten: ["5", "6", "7"],
        richtig: 2
    },
    {
        frage: "Was ist 2 + 2?",
        antworten: ["3", "4", "5"],
        richtig: 1
    }
];

let aktuelleFrageIndex = 0;
let punkte = 0;

function zeigeFrage() {
    const frage = quiz[aktuelleFrageIndex];
    console.log(`\nFrage ${aktuelleFrageIndex + 1}: ${frage.frage}`);
    
    frage.antworten.forEach((antwort, index) => {
        console.log(`${index + 1}. ${antwort}`);
    });
}

function pruefeAntwort(antwortIndex) {
    const frage = quiz[aktuelleFrageIndex];
    
    if (antwortIndex === frage.richtig) {
        console.log("✓ Richtig!");
        punkte++;
    } else {
        console.log("✗ Falsch!");
    }
    
    aktuelleFrageIndex++;
    
    if (aktuelleFrageIndex < quiz.length) {
        zeigeFrage();
    } else {
        console.log(`\n🎉 Quiz beendet! ${punkte}/${quiz.length} Punkten`);
    }
}

// Quiz starten
zeigeFrage();
// pruefeAntwort(1);  // Antwort eingeben
```

---

## 🎯 Nächste Schritte

### Jetzt üben!

1. **Terminal-Version starten:**
   ```bash
   cd terminal-version/javascript
   node exercises/practice.js
   ```

2. **Web-Version nutzen:**
   ```
   http://localhost:5000
   → 🟨 JavaScript Tab
   ```

### Weiterführende Themen

- 📦 **ES6+ Features** - Moderne JavaScript-Syntax
- 🎨 **DOM & Events** - Webseiten interaktiv machen
- 🔄 **Async/Await** - Asynchrone Programmierung
- 🌐 **Fetch API** - Daten von APIs laden
- ⚛️ **React** - Moderne UI-Entwicklung
- 🖥️ **Node.js** - JavaScript auf dem Server
- 📱 **React Native** - Mobile Apps entwickeln

### 📚 Ressourcen

- 🌐 [MDN Web Docs](https://developer.mozilla.org/de/docs/Web/JavaScript)
- 📖 [JavaScript.info](https://javascript.info/)
- 🎓 [freeCodeCamp](https://www.freecodecamp.org/)
- 💬 [JavaScript Discord Community](https://discord.gg/javascript)

---

## 🔥 JavaScript vs. Python - Schnellvergleich

| Konzept | Python | JavaScript |
|---------|--------|------------|
| **Variable** | `name = "Max"` | `let name = "Max";` |
| **Konstante** | `NAME = "Max"` (Konvention) | `const name = "Max";` |
| **Ausgabe** | `print("Hallo")` | `console.log("Hallo");` |
| **Kommentar** | `# Kommentar` | `// Kommentar` |
| **Liste/Array** | `liste = [1, 2, 3]` | `let liste = [1, 2, 3];` |
| **Dictionary/Objekt** | `person = {"name": "Max"}` | `let person = {name: "Max"};` |
| **Funktion** | `def gruessen():` | `function gruessen() {` |
| **If-Bedingung** | `if alter >= 18:` | `if (alter >= 18) {` |
| **For-Schleife** | `for i in range(5):` | `for (let i = 0; i < 5; i++) {` |
| **String-Format** | `f"Hallo {name}"` | `` `Hallo ${name}` `` |

---

**Viel Erfolg beim JavaScript-Lernen! 🟨🚀**
