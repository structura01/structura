<div align="center">

<img src="assets/orbit-banner.svg" alt="STRUCTURA — ecosystem orbiting @gerivanc" width="100%"/>

<br/>

<img src="assets/structura-logo-400.png" alt="STRUCTURA logo" width="140"/>

### Erst Struktur. Immer sicherer Code.

Ein strukturiertes Ökosystem im Orbit von [**@gerivanc**](https://github.com/gerivanc): Repositorys, Werkzeuge und Studien zu Technologie und Cybersicherheit.

[![Live site](https://img.shields.io/badge/site-structura01.github.io-00ffff?style=for-the-badge&logo=githubpages&logoColor=white&labelColor=0d1117)](https://structura01.github.io/structura/index-de.html)
[![Main profile](https://img.shields.io/badge/core-@gerivanc-00ffff?style=for-the-badge&logo=github&logoColor=white&labelColor=0d1117)](https://github.com/gerivanc)
[![Website](https://img.shields.io/badge/web-gerivan.me-1f6feb?style=for-the-badge&logo=googlechrome&logoColor=white&labelColor=0d1117)](https://gerivan.me/index-de.html)
[![Status](https://img.shields.io/badge/status-url--status-2ea043?style=for-the-badge&logo=statuspage&logoColor=white&labelColor=0d1117)](https://url-status.gerivan.me)
[![Visitors](https://komarev.com/ghpvc/?username=structura01&label=VISITORS&style=for-the-badge&color=3ee6ff&labelColor=0d1117)](https://structura01.github.io/structura/index-de.html)
[![Pages deploy](https://img.shields.io/github/deployments/structura01/structura/github-pages?label=pages&style=for-the-badge&logo=github&labelColor=0d1117)](https://github.com/structura01/structura/deployments)

**[🌐 Website besuchen](https://structura01.github.io/structura/index-de.html)**

🇩🇪 **Deutsch** · 🇺🇸 [English](README.md) · 🇫🇷 [Français](README.fr.md) · 🇧🇷 [Português](README.pt.md)

</div>

---

## 📑 Inhalt

- [Was ist STRUCTURA?](#️-was-ist-structura)
- [Der Orbit – Projektkarte](#-der-orbit)
- [Die Website](#-die-website)
- [Aufbau des Repositorys](#️-aufbau-des-repositorys)
- [Technik](#-technik)
- [Kontakt und Lizenz](#-kontakt-und-lizenz)

---

## 🛰️ Was ist STRUCTURA?

**STRUCTURA** ist das Partnerkonto von [@gerivanc](https://github.com/gerivanc). Es arbeitet wie ein Satellit: Es umkreist die Hauptprojekte und kümmert sich um die *Struktur* um sie herum – wie Repositorys entstehen, dokumentiert, getestet und sicher gehalten werden.

| | Säule | Was dazugehört |
|:--:|---|---|
| 🧱 | **Aufbau von Repositorys** | Vorlagen, Konventionen und Startstrukturen für neue Projekte |
| 🔐 | **Cybersicherheit** | Passwortgenerierung, Entropie, Authentifizierung (2FA / FIDO2) und E-Mail-Sicherheit (SPF · DKIM · DMARC · ARC · BIMI) |
| ⚙️ | **Automatisierung und CI** | GitHub-Actions-Workflows, Pakete (PyPI), Builds (CMake) und Überwachung rund um die Uhr |
| 📚 | **Wissen** | Lernmaterial, das komplexe Sicherheitskonzepte in praktische Werkzeuge verwandelt |

> Die Projekte selbst leben im Kern, **[@gerivanc](https://github.com/gerivanc)**. STRUCTURA kartiert sie, dokumentiert sie und hält den Standard für alle einheitlich.

---

## 🌌 Der Orbit

**11 Projekte · 4 Orbits · 10 Web-Apps online.** Jedes Projekt hat eine Live-Version und ein offenes Repository.

### 📅 Orbit · Produktivität im Alltag

| | Projekt | Was es bietet | Technik | Ausprobieren | Repo |
|:--:|---|---|---|---|---|
| 📅 | **[Salve aí na sua Agenda](https://gerivan.me/index-de.html#salveai)** | Von einem gesprochenen „marca aí“ („trag’s ein“) in Sekunden zum Google Kalender, auf einem Live-Kalenderblatt. | JavaScript · PWA · 🇧🇷 PT-BR | [Live](https://salveai.gerivan.me/) | [Repo](https://github.com/gerivanc/salveai.gerivan.me) |
| 💬 | **[ZapDirect](https://gerivan.me/index-de.html#zapdirect)** | Von der Telefonnummer zum WhatsApp-Chat – ohne den Kontakt zu speichern. | JavaScript · PWA | [Live](https://zap.gerivan.me/) | [Repo](https://github.com/gerivanc/ZapDirect) |
| 🧮 | **[CalcDirect](https://gerivan.me/index-de.html#calcdirect)** 🆕 | Der Handy-Taschenrechner ganz ohne Werbung – Standard, wissenschaftlich, Programmierer, Graphen, Datum, Währungen und 28 Einheitenumrechner, sogar offline. | JavaScript · PWA | [Live](https://calc.gerivan.me/) | [Repo](https://github.com/gerivanc/CalcDirect) |

### 🛡️ Orbit · Schutz für Domains, E-Mails und Texte

| | Projekt | Was es bietet | Technik | Ausprobieren | Repo |
|:--:|---|---|---|---|---|
| 🛰️ | **[DOMAIN X-RAY · url-status](https://gerivan.me/index-de.html#domain-xray)** | Ein persönlicher Satellit, der jede Domain durchleuchtet und ihre Sicherheit von A+ bis F benotet. | JavaScript · GitHub Actions | [Live](https://url-status.gerivan.me/) | [Repo](https://github.com/gerivanc/url-status) |
| 🔐 | **[MTA-STS · gerivan.me](https://gerivan.me/index-de.html#mta-sts)** | Der unsichtbare Torwächter, der jede E-Mail an @gerivan.me durch einen verschlüsselten Tunnel zwingt. | RFC 8461 · RFC 8460 | [Live](https://mta-sts.gerivan.me/) | [Repo](https://github.com/gerivanc/mta-sts.gerivan.me) |
| 👁️ | **[TXT.MAG](https://gerivan.me/index-de.html#txt-mag)** | Das Röntgengerät für unsichtbaren Text: deckt versteckte Prompts, Trojan Source und Homoglyphen auf – und signiert deine Texte unsichtbar. v1.0.6 meldet außerdem Extraktionsverlust (U+FFFD) aus PDFs. | Python · JavaScript · PWA | [Live](https://txt-mag.gerivan.me/) | [Repo](https://github.com/gerivanc/TXT.MAG) |

### 🔑 Orbit · Labor für Passwörter und Passphrasen

| | Projekt | Was es bietet | Technik | Ausprobieren | Repo |
|:--:|---|---|---|---|---|
| 🧩 | **[XPhrase Generation v2.0.0](https://gerivan.me/index-de.html#xphrase)** | Sinnvolle Passphrasen auf Portugiesisch, Englisch und Deutsch – mit Entropie, gemessen auf die Nachkommastelle. | Python · JavaScript · PWA | [Live](https://xphrase.gerivan.me/xphrase.html) | [Repo](https://github.com/gerivanc/xphrase) |
| 🧬 | **[DNAPass Password Generator](https://gerivan.me/index-de.html#dnapass)** | Passwörter nach dem Vorbild von DNA-Nukleotidsequenzen, geschrieben in modernem C++ – einzigartig wie jedes Lebewesen. | C++ · CMake · PWA | [Live](https://dnapass.gerivan.me/dnapass.html) | [Repo](https://github.com/gerivanc/dnapass-password-generator) |
| 🌐 | **[EntroPy Password Generator · Web](https://gerivan.me/index-de.html#entropy-web)** | EntroPy im Browser: 20 fertige Modi, eigene Längen und eine Entropieanzeige in Echtzeit. | JavaScript · Web | [Live](https://entropy.gerivan.me/entropyweb.html) | [Repo](https://github.com/gerivanc/entropy-password-web) |
| 🔒 | **[EntroPy Password Generator · CLI](https://gerivan.me/index-de.html#entropy-cli)** | Das Projekt, mit dem alles begann: ein sicherer, anpassbarer Passwortgenerator in Python für das Terminal. | Python · CLI · PyPI | [PyPI](https://pypi.org/project/entropy-password-generator/) | [Repo](https://github.com/gerivanc/entropy-password-generator) |

### 🧠 Orbit · KI-Visualisierung

| | Projekt | Was es bietet | Technik | Ausprobieren | Repo |
|:--:|---|---|---|---|---|
| 🧠 | **[Transformers & Cyber Neural Network](https://gerivan.me/index-de.html#neural-network)** | Zwei interaktive Visualisierungen, mit denen du einem neuronalen Netz live im Browser beim Lernen zusiehst. | JavaScript · TensorFlow.js | [Live](https://transformers.gerivan.me/) | [Repo](https://github.com/gerivanc/transformers) |

> ⭐ Hilft dir ein Projekt weiter? Dann gib ihm einen Stern – das hält die Ideen in Bewegung!

---

## 🌐 Die Website

**[structura01.github.io/structura](https://structura01.github.io/structura/index-de.html)** – veröffentlicht mit GitHub Pages aus dem Ordner `docs/` des Branches `main`, in vier Sprachen: **Deutsch** (`index-de.html`), **Englisch** (`index.html`), **Französisch** (`index-fr.html`) und **Portugiesisch** (`index-pt.html`).

Die deutschen und französischen Seiten werden aus den englischen erzeugt: Bearbeite die englische Seite und `i18n/de.json` / `i18n/fr.json` und führe dann `python3 tools/build_i18n.py` aus. Das Skript hält auch das Sprachmenü und die Dateiversionen auf allen Seiten synchron.

Sie nutzt das Designsystem von [gerivan.me](https://gerivan.me/index-de.html) und folgt denselben Sicherheitsregeln:

- 🛡️ **Strikte Content Security Policy**: keine Inline-Skripte oder -Stile; nur die eigenen Dateien der Website laufen
- 🔤 **Selbst gehostete Schriften** (SIL OFL): Orbitron, Atkinson Hyperlegible und JetBrains Mono – keine Anfragen an fremde Schriftdienste
- 🚫 **Keine Tracker, keine Cookies, keine Analytics**; die Anzeigeeinstellungen bleiben in deinem Browser
- ♿ **Barrierefreiheit**: Textgröße A / A+ / A++, hoher Kontrast, helles/dunkles Design, abschaltbare Animationen und vollständige Tastaturbedienung (`T` Design · `L` Sprache · `A` Anzeigeoptionen)

---

## 🗂️ Aufbau des Repositorys

```text
structura/
├── README.md            ← englische Version (Hauptversion)
├── README.de.md         ← du bist hier (Deutsch)
├── README.fr.md         ← französische Version
├── README.pt.md         ← portugiesische Version
├── assets/              ← Grafiken für die README (Orbit-Banner, Logo)
├── docs/                ← GitHub-Pages-Website
│   ├── index.html       ← englische Seite
│   ├── index-de.html    ← deutsche Seite (generiert)
│   ├── index-fr.html    ← französische Seite (generiert)
│   ├── index-pt.html    ← portugiesische Seite
│   ├── about.html       ← Über-Seite (Englisch)
│   ├── about-de.html    ← Über-Seite (Deutsch, generiert)
│   ├── about-fr.html    ← Über-Seite (Französisch, generiert)
│   ├── about-pt.html    ← Über-Seite (Portugiesisch)
│   ├── assets/          ← CSS, JS, Favicons, Open-Graph-Bild
│   └── fonts/           ← selbst gehostete Schriften + Lizenzen (OFL)
├── i18n/                ← deutsche und französische Texte
├── tools/               ← Sprachgenerator (build_i18n.py)
└── extras/              ← Markenmaterial (GitHub-Bio, Avatar, Vorschauen)
```

---

## 🧰 Technik

<p>
<img alt="Python" src="https://img.shields.io/badge/Python-0d1117?style=flat-square&logo=python&logoColor=00ffff"/>
<img alt="C++" src="https://img.shields.io/badge/C++-0d1117?style=flat-square&logo=cplusplus&logoColor=00ffff"/>
<img alt="Rust" src="https://img.shields.io/badge/Rust-0d1117?style=flat-square&logo=rust&logoColor=00ffff"/>
<img alt="HTML / CSS / JS" src="https://img.shields.io/badge/HTML%20%2F%20CSS%20%2F%20JS-0d1117?style=flat-square&logo=html5&logoColor=00ffff"/>
<img alt="GitHub Actions" src="https://img.shields.io/badge/GitHub%20Actions-0d1117?style=flat-square&logo=githubactions&logoColor=00ffff"/>
<img alt="GitHub Pages" src="https://img.shields.io/badge/GitHub%20Pages-0d1117?style=flat-square&logo=githubpages&logoColor=00ffff"/>
<img alt="Kali Linux" src="https://img.shields.io/badge/Kali%20Linux-0d1117?style=flat-square&logo=kalilinux&logoColor=00ffff"/>
<img alt="Cloudflare" src="https://img.shields.io/badge/Cloudflare-0d1117?style=flat-square&logo=cloudflare&logoColor=00ffff"/>
</p>

---

## 📬 Kontakt und Lizenz

- 🐙 Kern: [github.com/gerivanc](https://github.com/gerivanc)
- 🛰️ Satellit: [github.com/structura01](https://github.com/structura01)
- 📫 E-Mail: [ask@gerivan.me](mailto:ask@gerivan.me)
- 🌍 Brasilien

Ideen, Issues und Kooperationen sind willkommen – eröffne ein [Issue](https://github.com/structura01/structura/issues) oder schreib eine E-Mail.

Inhalte stehen unter der **MIT-Lizenz**. Die Schriften in `docs/fonts/` werden unter der **SIL Open Font License** verbreitet (Lizenzdateien liegen bei).

---

<div align="center">
<sub>🛰️ STRUCTURA · im Orbit von <a href="https://github.com/gerivanc">@gerivanc</a> · <a href="https://gerivan.me/index-de.html">gerivan.me</a> · <a href="https://structura01.github.io/structura/index-de.html">structura01.github.io/structura</a></sub>
<br>
<sub>© 2022-2027 STRUCTURA · GERIVAN COSTA DOS SANTOS · ALLE RECHTE VORBEHALTEN</sub>
</div>
