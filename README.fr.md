<div align="center">

<img src="assets/orbit-banner.svg" alt="STRUCTURA — ecosystem orbiting @gerivanc" width="100%"/>

<br/>

<img src="assets/structura-logo-400.png" alt="STRUCTURA logo" width="140"/>

### La structure d’abord. Un code toujours sûr.

Un écosystème structuré en orbite autour de [**@gerivanc**](https://github.com/gerivanc) : dépôts, outils et études sur la technologie et la cybersécurité.

[![Live site](https://img.shields.io/badge/site-structura01.github.io-00ffff?style=for-the-badge&logo=githubpages&logoColor=white&labelColor=0d1117)](https://structura01.github.io/structura/index-fr.html)
[![Main profile](https://img.shields.io/badge/core-@gerivanc-00ffff?style=for-the-badge&logo=github&logoColor=white&labelColor=0d1117)](https://github.com/gerivanc)
[![Website](https://img.shields.io/badge/web-gerivan.me-1f6feb?style=for-the-badge&logo=googlechrome&logoColor=white&labelColor=0d1117)](https://gerivan.me/index-fr.html)
[![Status](https://img.shields.io/badge/status-url--status-2ea043?style=for-the-badge&logo=statuspage&logoColor=white&labelColor=0d1117)](https://url-status.gerivan.me)
[![Visitors](https://komarev.com/ghpvc/?username=structura01&label=VISITORS&style=for-the-badge&color=3ee6ff&labelColor=0d1117)](https://structura01.github.io/structura/index-fr.html)
[![Pages deploy](https://img.shields.io/github/deployments/structura01/structura/github-pages?label=pages&style=for-the-badge&logo=github&labelColor=0d1117)](https://github.com/structura01/structura/deployments)

**[🌐 Visiter le site](https://structura01.github.io/structura/index-fr.html)**

🇩🇪 [Deutsch](README.de.md) · 🇺🇸 [English](README.md) · 🇫🇷 **Français** · 🇧🇷 [Português](README.pt.md)

</div>

---

## 📑 Sommaire

- [Qu’est-ce que STRUCTURA ?](#️-quest-ce-que-structura)
- [L’orbite — carte des projets](#-lorbite)
- [Le site](#-le-site)
- [Organisation du dépôt](#️-organisation-du-dépôt)
- [Technologies](#-technologies)
- [Contact et licence](#-contact-et-licence)

---

## 🛰️ Qu’est-ce que STRUCTURA ?

**STRUCTURA** est le compte compagnon de [@gerivanc](https://github.com/gerivanc). Il fonctionne comme un satellite : il gravite autour des projets principaux et prend soin de la *structure* qui les entoure — la façon dont les dépôts naissent, sont documentés, testés et maintenus en sécurité.

| | Pilier | Ce que cela couvre |
|:--:|---|---|
| 🧱 | **Structure des dépôts** | Modèles, conventions et structures de départ pour les nouveaux projets |
| 🔐 | **Cybersécurité** | Génération de mots de passe, entropie, authentification (2FA / FIDO2) et sécurité des e-mails (SPF · DKIM · DMARC · ARC · BIMI) |
| ⚙️ | **Automatisation et CI** | Workflows GitHub Actions, paquets (PyPI), builds (CMake) et surveillance permanente |
| 📚 | **Savoir** | Des contenus pédagogiques qui transforment des concepts de sécurité complexes en outils pratiques |

> Les projets eux-mêmes vivent dans le noyau, **[@gerivanc](https://github.com/gerivanc)**. STRUCTURA les cartographie, les documente et garde le même standard pour tous.

---

## 🌌 L’orbite

**11 projets · 4 orbites · 10 applications web en ligne.** Chaque projet a une version en ligne et un dépôt ouvert.

### 📅 Orbite · Productivité au quotidien

| | Projet | Ce qu’il apporte | Technologies | Essayer | Dépôt |
|:--:|---|---|---|---|---|
| 📅 | **[Salve aí na sua Agenda](https://gerivan.me/index-fr.html#salveai)** | D’un « marca aí » (« note-le ») dit à voix haute à Google Agenda en quelques secondes, sur une feuille de calendrier en direct. | JavaScript · PWA · 🇧🇷 PT-BR | [En ligne](https://salveai.gerivan.me/) | [Dépôt](https://github.com/gerivanc/salveai.gerivan.me) |
| 💬 | **[ZapDirect](https://gerivan.me/index-fr.html#zapdirect)** | D’un numéro de téléphone à une conversation WhatsApp, sans enregistrer le contact. | JavaScript · PWA | [En ligne](https://zap.gerivan.me/) | [Dépôt](https://github.com/gerivanc/ZapDirect) |
| 🧮 | **[CalcDirect](https://gerivan.me/index-fr.html#calcdirect)** 🆕 | La calculatrice du téléphone sans aucune publicité : standard, scientifique, programmeur, graphiques, dates, devises et 28 convertisseurs d’unités, même hors ligne. | JavaScript · PWA | [En ligne](https://calc.gerivan.me/) | [Dépôt](https://github.com/gerivanc/CalcDirect) |

### 🛡️ Orbite · Défense des domaines, e-mails et textes

| | Projet | Ce qu’il apporte | Technologies | Essayer | Dépôt |
|:--:|---|---|---|---|---|
| 🛰️ | **[DOMAIN X-RAY · url-status](https://gerivan.me/index-fr.html#domain-xray)** | Un satellite personnel qui radiographie n’importe quel domaine et note sa sécurité de A+ à F. | JavaScript · GitHub Actions | [En ligne](https://url-status.gerivan.me/) | [Dépôt](https://github.com/gerivanc/url-status) |
| 🔐 | **[MTA-STS · gerivan.me](https://gerivan.me/index-fr.html#mta-sts)** | Le gardien invisible qui fait passer chaque e-mail destiné à @gerivan.me par un tunnel chiffré. | RFC 8461 · RFC 8460 | [En ligne](https://mta-sts.gerivan.me/) | [Dépôt](https://github.com/gerivanc/mta-sts.gerivan.me) |
| 👁️ | **[TXT.MAG](https://gerivan.me/index-fr.html#txt-mag)** | La radiographie du texte invisible : révèle les prompts cachés, Trojan Source et les homoglyphes — et signe vos textes de façon invisible. La v1.0.6 signale aussi les pertes d’extraction (U+FFFD) des PDF. | Python · JavaScript · PWA | [En ligne](https://txt-mag.gerivan.me/) | [Dépôt](https://github.com/gerivanc/TXT.MAG) |

### 🔑 Orbite · Laboratoire de mots et phrases de passe

| | Projet | Ce qu’il apporte | Technologies | Essayer | Dépôt |
|:--:|---|---|---|---|---|
| 🧩 | **[XPhrase Generation v2.0.0](https://gerivan.me/index-fr.html#xphrase)** | Des phrases de passe qui ont du sens, en portugais, en anglais et en allemand, avec une entropie mesurée à la décimale près. | Python · JavaScript · PWA | [En ligne](https://xphrase.gerivan.me/xphrase.html) | [Dépôt](https://github.com/gerivanc/xphrase) |
| 🧬 | **[DNAPass Password Generator](https://gerivan.me/index-fr.html#dnapass)** | Des mots de passe inspirés des séquences de nucléotides de l’ADN, écrits en C++ moderne — uniques comme chaque être vivant. | C++ · CMake · PWA | [En ligne](https://dnapass.gerivan.me/dnapass.html) | [Dépôt](https://github.com/gerivanc/dnapass-password-generator) |
| 🌐 | **[EntroPy Password Generator · Web](https://gerivan.me/index-fr.html#entropy-web)** | EntroPy dans le navigateur : 20 modes prêts à l’emploi, longueurs personnalisées et entropie affichée en direct. | JavaScript · Web | [En ligne](https://entropy.gerivan.me/entropyweb.html) | [Dépôt](https://github.com/gerivanc/entropy-password-web) |
| 🔒 | **[EntroPy Password Generator · CLI](https://gerivan.me/index-fr.html#entropy-cli)** | Le projet par lequel tout a commencé : un générateur de mots de passe en Python, sûr et personnalisable, pour le terminal. | Python · CLI · PyPI | [PyPI](https://pypi.org/project/entropy-password-generator/) | [Dépôt](https://github.com/gerivanc/entropy-password-generator) |

### 🧠 Orbite · Visualisation de l’IA

| | Projet | Ce qu’il apporte | Technologies | Essayer | Dépôt |
|:--:|---|---|---|---|---|
| 🧠 | **[Transformers & Cyber Neural Network](https://gerivan.me/index-fr.html#neural-network)** | Deux visualisations interactives pour regarder un réseau de neurones apprendre, en direct dans le navigateur. | JavaScript · TensorFlow.js | [En ligne](https://transformers.gerivan.me/) | [Dépôt](https://github.com/gerivanc/transformers) |

> ⭐ Si un projet vous aide, donnez-lui une étoile : cela fait circuler les idées !

---

## 🌐 Le site

**[structura01.github.io/structura](https://structura01.github.io/structura/index-fr.html)** — publié avec GitHub Pages depuis le dossier `docs/` de la branche `main`, en quatre langues : **allemand** (`index-de.html`), **anglais** (`index.html`), **français** (`index-fr.html`) et **portugais** (`index-pt.html`).

Les pages allemandes et françaises sont générées à partir des pages anglaises : modifiez la page anglaise et `i18n/de.json` / `i18n/fr.json`, puis lancez `python3 tools/build_i18n.py`. Le script synchronise aussi le menu des langues et la version des fichiers sur toutes les pages.

Il partage le système de design de [gerivan.me](https://gerivan.me/index-fr.html) et suit les mêmes règles de sécurité :

- 🛡️ **Content Security Policy stricte** : aucun script ni style inline ; seuls les fichiers du site s’exécutent
- 🔤 **Polices auto-hébergées** (SIL OFL) : Orbitron, Atkinson Hyperlegible et JetBrains Mono — aucune requête vers un service de polices tiers
- 🚫 **Aucun traqueur, aucun cookie, aucun outil d’analyse** ; les préférences d’affichage restent dans votre navigateur
- ♿ **Accessibilité** : taille du texte A / A+ / A++, contraste élevé, thème clair/sombre, animations désactivables et navigation complète au clavier (`T` thème · `L` langue · `A` options d’affichage)

---

## 🗂️ Organisation du dépôt

```text
structura/
├── README.md            ← version anglaise (principale)
├── README.de.md         ← version allemande
├── README.fr.md         ← vous êtes ici (français)
├── README.pt.md         ← version portugaise
├── assets/              ← visuels du README (bannière, logo)
├── docs/                ← site GitHub Pages
│   ├── index.html       ← page anglaise
│   ├── index-de.html    ← page allemande (générée)
│   ├── index-fr.html    ← page française (générée)
│   ├── index-pt.html    ← page portugaise
│   ├── about.html       ← page À propos (anglais)
│   ├── about-de.html    ← page À propos (allemand, générée)
│   ├── about-fr.html    ← page À propos (français, générée)
│   ├── about-pt.html    ← page À propos (portugais)
│   ├── assets/          ← CSS, JS, favicons, image Open Graph
│   └── fonts/           ← polices auto-hébergées + licences (OFL)
├── i18n/                ← textes allemands et français
├── tools/               ← générateur de langues (build_i18n.py)
└── extras/              ← éléments de marque (bio GitHub, avatar, aperçus)
```

---

## 🧰 Technologies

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

## 📬 Contact et licence

- 🐙 Noyau : [github.com/gerivanc](https://github.com/gerivanc)
- 🛰️ Satellite : [github.com/structura01](https://github.com/structura01)
- 📫 E-mail : [ask@gerivan.me](mailto:ask@gerivan.me)
- 🌍 Brésil

Idées, issues et collaborations sont les bienvenues — ouvrez une [issue](https://github.com/structura01/structura/issues) ou envoyez un e-mail.

Contenu sous **licence MIT**. Les polices de `docs/fonts/` sont distribuées sous **SIL Open Font License** (fichiers de licence inclus).

---

<div align="center">
<sub>🛰️ STRUCTURA · en orbite autour de <a href="https://github.com/gerivanc">@gerivanc</a> · <a href="https://gerivan.me/index-fr.html">gerivan.me</a> · <a href="https://structura01.github.io/structura/index-fr.html">structura01.github.io/structura</a></sub>
<br>
<sub>© 2022-2027 STRUCTURA · GERIVAN COSTA DOS SANTOS · TOUS DROITS RÉSERVÉS</sub>
</div>
