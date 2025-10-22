# 🌐 HTML & CSS Grundlagen - Komplette Einführung

## 📚 Inhaltsverzeichnis
1. [Was ist HTML?](#was-ist-html)
2. [HTML Grundstruktur](#html-grundstruktur)
3. [Wichtige HTML-Tags](#wichtige-html-tags)
4. [Was ist CSS?](#was-ist-css)
5. [CSS-Selektoren](#css-selektoren)
6. [CSS-Eigenschaften](#css-eigenschaften)
7. [Layout mit Flexbox](#layout-mit-flexbox)
8. [Responsive Design](#responsive-design)
9. [Praktische Beispiele](#praktische-beispiele)

---

## Was ist HTML?

**HTML** (HyperText Markup Language) ist die **Struktursprache des Webs**. Sie definiert den Inhalt und die Struktur von Webseiten.

### 🌟 Was macht HTML?

- ✅ **Strukturiert Inhalte** - Überschriften, Absätze, Listen
- ✅ **Erstellt Links** - Verbindungen zwischen Seiten
- ✅ **Bindet Medien ein** - Bilder, Videos, Audio
- ✅ **Formulare** - Benutzereingaben erfassen
- ✅ **Semantik** - Bedeutung von Inhalten klar machen

### 💡 HTML ist KEINE Programmiersprache!

HTML ist eine **Markup-Sprache** (Auszeichnungssprache), keine Programmiersprache. Sie beschreibt nur die Struktur, nicht die Logik.

---

## HTML Grundstruktur

### Minimale HTML-Seite

```html
<!DOCTYPE html>
<html lang="de">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Meine erste Webseite</title>
</head>
<body>
    <h1>Hallo Welt!</h1>
    <p>Das ist meine erste Webseite.</p>
</body>
</html>
```

### Erklärung der Struktur

```html
<!DOCTYPE html>           <!-- Dokumenttyp-Deklaration (HTML5) -->
<html lang="de">          <!-- Wurzelelement, Sprache: Deutsch -->
<head>                    <!-- Metadaten (unsichtbar für Benutzer) -->
    <meta charset="UTF-8">              <!-- Zeichensatz -->
    <meta name="viewport" content="..."> <!-- Responsive Design -->
    <title>Titel</title>                <!-- Titel im Browser-Tab -->
</head>
<body>                    <!-- Sichtbarer Inhalt -->
    <!-- Hier kommt der Inhalt -->
</body>
</html>
```

---

## Wichtige HTML-Tags

### 📝 Text-Elemente

```html
<!-- Überschriften (h1 = größte, h6 = kleinste) -->
<h1>Hauptüberschrift</h1>
<h2>Unterüberschrift</h2>
<h3>Kleinere Überschrift</h3>
<h4>Noch kleinere Überschrift</h4>
<h5>Sehr kleine Überschrift</h5>
<h6>Kleinste Überschrift</h6>

<!-- Absätze -->
<p>Das ist ein Absatz mit normalem Text.</p>

<!-- Textformatierung -->
<strong>Fetter Text</strong>
<em>Kursiver Text</em>
<mark>Markierter Text</mark>
<small>Kleiner Text</small>
<del>Durchgestrichener Text</del>
<u>Unterstrichener Text</u>

<!-- Zeilenumbruch -->
<p>Erste Zeile<br>Zweite Zeile</p>

<!-- Horizontale Linie -->
<hr>
```

### 🔗 Links

```html
<!-- Einfacher Link -->
<a href="https://www.google.com">Google öffnen</a>

<!-- Link in neuem Tab -->
<a href="https://www.google.com" target="_blank">Google in neuem Tab</a>

<!-- Link zu anderer Seite -->
<a href="kontakt.html">Kontakt</a>

<!-- Link mit Anker (zu ID auf derselben Seite) -->
<a href="#kapitel2">Zu Kapitel 2 springen</a>
<h2 id="kapitel2">Kapitel 2</h2>

<!-- E-Mail Link -->
<a href="mailto:info@example.com">E-Mail senden</a>

<!-- Telefon Link -->
<a href="tel:+491234567890">Anrufen</a>
```

### 🖼️ Bilder

```html
<!-- Einfaches Bild -->
<img src="bild.jpg" alt="Beschreibung des Bildes">

<!-- Mit Größenangabe -->
<img src="foto.jpg" alt="Foto" width="300" height="200">

<!-- Bild als Link -->
<a href="https://www.example.com">
    <img src="logo.png" alt="Logo">
</a>
```

### 📋 Listen

```html
<!-- Ungeordnete Liste (Bullet Points) -->
<ul>
    <li>Erster Punkt</li>
    <li>Zweiter Punkt</li>
    <li>Dritter Punkt</li>
</ul>

<!-- Geordnete Liste (Nummeriert) -->
<ol>
    <li>Schritt 1</li>
    <li>Schritt 2</li>
    <li>Schritt 3</li>
</ol>

<!-- Verschachtelte Listen -->
<ul>
    <li>Obst
        <ul>
            <li>Äpfel</li>
            <li>Bananen</li>
        </ul>
    </li>
    <li>Gemüse
        <ul>
            <li>Karotten</li>
            <li>Brokkoli</li>
        </ul>
    </li>
</ul>
```

### 📊 Tabellen

```html
<table>
    <thead>
        <tr>
            <th>Name</th>
            <th>Alter</th>
            <th>Stadt</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>Anna</td>
            <td>25</td>
            <td>Berlin</td>
        </tr>
        <tr>
            <td>Max</td>
            <td>30</td>
            <td>München</td>
        </tr>
    </tbody>
</table>
```

### 📝 Formulare

```html
<form action="/submit" method="POST">
    <!-- Textfeld -->
    <label for="name">Name:</label>
    <input type="text" id="name" name="name" placeholder="Ihr Name">
    
    <!-- E-Mail -->
    <label for="email">E-Mail:</label>
    <input type="email" id="email" name="email" required>
    
    <!-- Passwort -->
    <label for="password">Passwort:</label>
    <input type="password" id="password" name="password">
    
    <!-- Nummer -->
    <label for="alter">Alter:</label>
    <input type="number" id="alter" name="alter" min="0" max="120">
    
    <!-- Textarea -->
    <label for="nachricht">Nachricht:</label>
    <textarea id="nachricht" name="nachricht" rows="4"></textarea>
    
    <!-- Checkbox -->
    <input type="checkbox" id="newsletter" name="newsletter">
    <label for="newsletter">Newsletter abonnieren</label>
    
    <!-- Radio Buttons -->
    <p>Geschlecht:</p>
    <input type="radio" id="maennlich" name="geschlecht" value="m">
    <label for="maennlich">Männlich</label>
    <input type="radio" id="weiblich" name="geschlecht" value="w">
    <label for="weiblich">Weiblich</label>
    
    <!-- Dropdown -->
    <label for="land">Land:</label>
    <select id="land" name="land">
        <option value="de">Deutschland</option>
        <option value="at">Österreich</option>
        <option value="ch">Schweiz</option>
    </select>
    
    <!-- Submit Button -->
    <button type="submit">Absenden</button>
</form>
```

### 🎨 Container & Semantik

```html
<!-- Generische Container -->
<div>Ein Block-Element</div>
<span>Ein Inline-Element</span>

<!-- Semantische Elemente (HTML5) -->
<header>
    <nav>
        <a href="#home">Home</a>
        <a href="#about">Über uns</a>
    </nav>
</header>

<main>
    <article>
        <h2>Artikel-Titel</h2>
        <p>Artikel-Inhalt...</p>
    </article>
    
    <section>
        <h2>Abschnitt</h2>
        <p>Abschnitts-Inhalt...</p>
    </section>
    
    <aside>
        <p>Seitenleiste</p>
    </aside>
</main>

<footer>
    <p>&copy; 2025 Meine Webseite</p>
</footer>
```

---

## Was ist CSS?

**CSS** (Cascading Style Sheets) ist die **Gestaltungssprache** für Webseiten. Sie definiert Farben, Schriften, Layouts und Animationen.

### 🎨 Was macht CSS?

- ✅ **Farben & Schriften** - Visuelles Design
- ✅ **Layout** - Positionierung von Elementen
- ✅ **Responsive Design** - Anpassung an verschiedene Bildschirmgrößen
- ✅ **Animationen** - Bewegung und Übergänge
- ✅ **Effekte** - Schatten, Rahmen, Filter

### CSS einbinden

```html
<!-- 1. Inline (nicht empfohlen) -->
<p style="color: red;">Roter Text</p>

<!-- 2. Internal (im <head>) -->
<head>
    <style>
        p {
            color: blue;
        }
    </style>
</head>

<!-- 3. External (separate Datei, EMPFOHLEN) -->
<head>
    <link rel="stylesheet" href="styles.css">
</head>
```

---

## CSS-Selektoren

```css
/* Element-Selektor */
p {
    color: blue;
}

/* Klassen-Selektor (.) */
.wichtig {
    color: red;
    font-weight: bold;
}

/* ID-Selektor (#) */
#header {
    background-color: gray;
}

/* Mehrere Selektoren */
h1, h2, h3 {
    font-family: Arial, sans-serif;
}

/* Nachfahren-Selektor */
div p {
    /* Alle <p> innerhalb von <div> */
    margin: 10px;
}

/* Kind-Selektor */
div > p {
    /* Nur direkte <p> Kinder von <div> */
    padding: 5px;
}

/* Pseudo-Klassen */
a:hover {
    /* Wenn Maus über Link */
    color: red;
}

a:visited {
    /* Besuchte Links */
    color: purple;
}

input:focus {
    /* Fokussiertes Eingabefeld */
    border-color: blue;
}

/* Pseudo-Elemente */
p::first-line {
    font-weight: bold;
}

p::before {
    content: "→ ";
}
```

---

## CSS-Eigenschaften

### 🎨 Farben

```css
.element {
    /* Farbnamen */
    color: red;
    
    /* Hex */
    color: #FF0000;
    
    /* RGB */
    color: rgb(255, 0, 0);
    
    /* RGBA (mit Transparenz) */
    color: rgba(255, 0, 0, 0.5);
    
    /* HSL */
    color: hsl(0, 100%, 50%);
}

.box {
    background-color: lightblue;
    border-color: navy;
}
```

### ✏️ Text & Schriften

```css
.text {
    /* Schriftart */
    font-family: Arial, Helvetica, sans-serif;
    
    /* Schriftgröße */
    font-size: 16px;
    font-size: 1.2em;
    font-size: 2rem;
    
    /* Schriftstil */
    font-weight: bold;      /* 400 = normal, 700 = bold */
    font-style: italic;
    
    /* Text-Ausrichtung */
    text-align: left;       /* left, center, right, justify */
    
    /* Text-Dekoration */
    text-decoration: underline;
    text-decoration: none;  /* Entfernt Unterstreichung */
    
    /* Zeilenhöhe */
    line-height: 1.5;
    
    /* Textschatten */
    text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
}
```

### 📦 Box Model

```css
.box {
    /* Größe */
    width: 300px;
    height: 200px;
    
    /* Innenabstand */
    padding: 20px;
    padding: 10px 20px;           /* oben/unten links/rechts */
    padding: 10px 20px 30px 40px; /* oben rechts unten links */
    
    /* Außenabstand */
    margin: 20px;
    margin: 0 auto; /* Horizontal zentrieren */
    
    /* Rahmen */
    border: 2px solid black;
    border-radius: 10px;  /* Abgerundete Ecken */
    
    /* Schatten */
    box-shadow: 0 4px 6px rgba(0,0,0,0.1);
}
```

### 🎨 Hintergrund

```css
.element {
    /* Farbe */
    background-color: lightblue;
    
    /* Bild */
    background-image: url('bild.jpg');
    background-size: cover;       /* Vollständig bedecken */
    background-position: center;
    background-repeat: no-repeat;
    
    /* Gradient */
    background: linear-gradient(to right, red, blue);
    background: radial-gradient(circle, red, blue);
}
```

### 📍 Positionierung

```css
.element {
    /* Display */
    display: block;        /* Ganzeile */
    display: inline;       /* In derZeile */
    display: inline-block; /* Inline aber mit width/height */
    display: none;         /* Unsichtbar */
    
    /* Position */
    position: static;      /* Normal (Standard) */
    position: relative;    /* Relativ zur normalen Position */
    position: absolute;    /* Relativ zum nächsten positionierten Elternelement */
    position: fixed;       /* Relativ zum Viewport (bleibt beim Scrollen) */
    position: sticky;      /* Zwischen relative und fixed */
    
    /* Mit position: relative/absolute/fixed */
    top: 20px;
    right: 10px;
    bottom: 20px;
    left: 10px;
    
    /* Z-Index (Stapelreihenfolge) */
    z-index: 10;
}
```

---

## Layout mit Flexbox

### Container (Elternelement)

```css
.container {
    display: flex;
    
    /* Hauptachse */
    flex-direction: row;          /* horizontal (Standard) */
    flex-direction: column;       /* vertikal */
    
    /* Ausrichtung auf Hauptachse */
    justify-content: flex-start;  /* Anfang */
    justify-content: center;      /* Mitte */
    justify-content: flex-end;    /* Ende */
    justify-content: space-between; /* Gleichmäßig verteilt */
    justify-content: space-around;  /* Mit Abstand */
    
    /* Ausrichtung auf Querachse */
    align-items: flex-start;
    align-items: center;
    align-items: flex-end;
    align-items: stretch;         /* Strecken (Standard) */
    
    /* Umbruch */
    flex-wrap: nowrap;            /* Kein Umbruch (Standard) */
    flex-wrap: wrap;              /* Umbruch erlaubt */
    
    /* Abstand zwischen Items */
    gap: 20px;
}
```

### Items (Kindelemente)

```css
.item {
    /* Wachstumsfaktor */
    flex-grow: 1;     /* Kann wachsen */
    flex-shrink: 1;   /* Kann schrumpfen */
    flex-basis: 200px; /* Basisgröße */
    
    /* Kurzform */
    flex: 1;          /* flex-grow: 1, flex-shrink: 1, flex-basis: 0 */
    
    /* Individuelle Ausrichtung */
    align-self: center;
}
```

### Praktisches Beispiel

```html
<style>
    .container {
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 20px;
    }
    
    .box {
        flex: 1;
        padding: 20px;
        background: lightblue;
        text-align: center;
    }
</style>

<div class="container">
    <div class="box">Box 1</div>
    <div class="box">Box 2</div>
    <div class="box">Box 3</div>
</div>
```

---

## Responsive Design

### Media Queries

```css
/* Standard (Mobile First) */
.container {
    width: 100%;
    padding: 10px;
}

/* Tablets (768px und größer) */
@media (min-width: 768px) {
    .container {
        width: 750px;
        margin: 0 auto;
    }
}

/* Desktop (1024px und größer) */
@media (min-width: 1024px) {
    .container {
        width: 960px;
    }
}

/* Große Bildschirme (1200px und größer) */
@media (min-width: 1200px) {
    .container {
        width: 1140px;
    }
}
```

### Viewport Meta-Tag

```html
<meta name="viewport" content="width=device-width, initial-scale=1.0">
```

---

## Praktische Beispiele

### Beispiel 1: Einfache Navigationsleiste

```html
<!DOCTYPE html>
<html lang="de">
<head>
    <meta charset="UTF-8">
    <title>Navigation</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        nav {
            background-color: #333;
            padding: 1rem;
        }
        
        nav ul {
            display: flex;
            list-style: none;
            gap: 2rem;
            justify-content: center;
        }
        
        nav a {
            color: white;
            text-decoration: none;
            padding: 0.5rem 1rem;
            border-radius: 5px;
            transition: background-color 0.3s;
        }
        
        nav a:hover {
            background-color: #555;
        }
    </style>
</head>
<body>
    <nav>
        <ul>
            <li><a href="#home">Home</a></li>
            <li><a href="#about">Über uns</a></li>
            <li><a href="#services">Dienste</a></li>
            <li><a href="#contact">Kontakt</a></li>
        </ul>
    </nav>
</body>
</html>
```

### Beispiel 2: Karten-Layout

```html
<!DOCTYPE html>
<html lang="de">
<head>
    <meta charset="UTF-8">
    <title>Karten</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            padding: 2rem;
            background: #f0f0f0;
        }
        
        .container {
            display: flex;
            gap: 2rem;
            flex-wrap: wrap;
            justify-content: center;
        }
        
        .card {
            background: white;
            width: 300px;
            border-radius: 10px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            overflow: hidden;
            transition: transform 0.3s;
        }
        
        .card:hover {
            transform: translateY(-5px);
        }
        
        .card img {
            width: 100%;
            height: 200px;
            object-fit: cover;
        }
        
        .card-content {
            padding: 1.5rem;
        }
        
        .card h3 {
            margin-bottom: 0.5rem;
            color: #333;
        }
        
        .card p {
            color: #666;
            line-height: 1.6;
        }
        
        .card button {
            background: #007bff;
            color: white;
            border: none;
            padding: 0.5rem 1.5rem;
            border-radius: 5px;
            cursor: pointer;
            margin-top: 1rem;
        }
        
        .card button:hover {
            background: #0056b3;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="card">
            <img src="https://via.placeholder.com/300x200" alt="Bild 1">
            <div class="card-content">
                <h3>Karte 1</h3>
                <p>Beschreibung der ersten Karte mit interessantem Inhalt.</p>
                <button>Mehr erfahren</button>
            </div>
        </div>
        
        <div class="card">
            <img src="https://via.placeholder.com/300x200" alt="Bild 2">
            <div class="card-content">
                <h3>Karte 2</h3>
                <p>Beschreibung der zweiten Karte mit tollem Design.</p>
                <button>Mehr erfahren</button>
            </div>
        </div>
        
        <div class="card">
            <img src="https://via.placeholder.com/300x200" alt="Bild 3">
            <div class="card-content">
                <h3>Karte 3</h3>
                <p>Beschreibung der dritten Karte mit super Content.</p>
                <button>Mehr erfahren</button>
            </div>
        </div>
    </div>
</body>
</html>
```

### Beispiel 3: Responsive Formular

```html
<!DOCTYPE html>
<html lang="de">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Kontaktformular</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }
        
        .form-container {
            background: white;
            padding: 2rem;
            border-radius: 10px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            max-width: 500px;
            width: 100%;
        }
        
        h2 {
            margin-bottom: 1.5rem;
            color: #333;
            text-align: center;
        }
        
        .form-group {
            margin-bottom: 1.5rem;
        }
        
        label {
            display: block;
            margin-bottom: 0.5rem;
            color: #555;
            font-weight: bold;
        }
        
        input, textarea, select {
            width: 100%;
            padding: 0.75rem;
            border: 2px solid #ddd;
            border-radius: 5px;
            font-size: 1rem;
            transition: border-color 0.3s;
        }
        
        input:focus, textarea:focus, select:focus {
            outline: none;
            border-color: #667eea;
        }
        
        textarea {
            resize: vertical;
            min-height: 100px;
        }
        
        button {
            width: 100%;
            padding: 1rem;
            background: #667eea;
            color: white;
            border: none;
            border-radius: 5px;
            font-size: 1.1rem;
            font-weight: bold;
            cursor: pointer;
            transition: background 0.3s;
        }
        
        button:hover {
            background: #5568d3;
        }
    </style>
</head>
<body>
    <div class="form-container">
        <h2>Kontaktieren Sie uns</h2>
        <form>
            <div class="form-group">
                <label for="name">Name</label>
                <input type="text" id="name" required>
            </div>
            
            <div class="form-group">
                <label for="email">E-Mail</label>
                <input type="email" id="email" required>
            </div>
            
            <div class="form-group">
                <label for="betreff">Betreff</label>
                <select id="betreff">
                    <option>Allgemeine Anfrage</option>
                    <option>Support</option>
                    <option>Feedback</option>
                </select>
            </div>
            
            <div class="form-group">
                <label for="nachricht">Nachricht</label>
                <textarea id="nachricht" required></textarea>
            </div>
            
            <button type="submit">Nachricht senden</button>
        </form>
    </div>
</body>
</html>
```

---

## 🎯 Nächste Schritte

### Weiterführende Themen

- 🎨 **CSS Grid** - Fortgeschrittenes Layout-System
- ✨ **CSS Animationen** - Bewegung und Übergänge
- 🎭 **CSS Transforms** - 2D/3D Transformationen
- 📱 **Mobile First Design** - Mobil-zentrierte Entwicklung
- ♿ **Accessibility** - Barrierefreies Webdesign
- 🚀 **CSS Preprocessors** - Sass, LESS
- 🎯 **CSS Frameworks** - Bootstrap, Tailwind CSS

### 📚 Ressourcen

- 🌐 [MDN Web Docs - HTML](https://developer.mozilla.org/de/docs/Web/HTML)
- 🌐 [MDN Web Docs - CSS](https://developer.mozilla.org/de/docs/Web/CSS)
- 🎓 [CSS-Tricks](https://css-tricks.com/)
- 🎮 [Flexbox Froggy](https://flexboxfroggy.com/) - Spielerisch Flexbox lernen
- 🎮 [Grid Garden](https://cssgridgarden.com/) - Spielerisch CSS Grid lernen

---

**Viel Erfolg beim Webdesign! 🌐🎨**
