<div align="center">

<img src="assets/orbit-banner.svg" alt="STRUCTURA — ecosystem orbiting @gerivanc" width="100%"/>

<br/>

<img src="assets/structura-logo-400.png" alt="STRUCTURA logo" width="140"/>

### Structure first. Secure code always.

A structured ecosystem orbiting [**@gerivanc**](https://github.com/gerivanc): repositories, tools and studies on technology and cybersecurity.

[![Live site](https://img.shields.io/badge/site-structura01.github.io-00ffff?style=for-the-badge&logo=githubpages&logoColor=white&labelColor=0d1117)](https://structura01.github.io/structura/)
[![Main profile](https://img.shields.io/badge/core-@gerivanc-00ffff?style=for-the-badge&logo=github&logoColor=white&labelColor=0d1117)](https://github.com/gerivanc)
[![Website](https://img.shields.io/badge/web-gerivan.me-1f6feb?style=for-the-badge&logo=googlechrome&logoColor=white&labelColor=0d1117)](https://gerivan.me)
[![Status](https://img.shields.io/badge/status-url--status-2ea043?style=for-the-badge&logo=statuspage&logoColor=white&labelColor=0d1117)](https://url-status.gerivan.me)
[![Visitors](https://komarev.com/ghpvc/?username=structura01&label=VISITORS&style=for-the-badge&color=3ee6ff&labelColor=0d1117)](https://structura01.github.io/structura/)
[![Pages deploy](https://img.shields.io/github/deployments/structura01/structura/github-pages?label=pages&style=for-the-badge&logo=github&labelColor=0d1117)](https://github.com/structura01/structura/deployments)

**[🌐 Visit the site](https://structura01.github.io/structura/)** · **[🇧🇷 Versão em português](#-versão-em-português)**

</div>

---

## 📑 Contents

- [What is STRUCTURA?](#️-what-is-structura)
- [The orbit — project map](#-the-orbit)
- [The website](#-the-website)
- [Repository layout](#-repository-layout)
- [Stack](#-stack)
- [Contact & license](#-contact--license)
- [Versão em português](#-versão-em-português)

---

## 🛰️ What is STRUCTURA?

**STRUCTURA** is the companion account of [@gerivanc](https://github.com/gerivanc). It works like a satellite: it orbits the main projects and takes care of the *structure* around them — how repositories are born, documented, tested and kept secure.

| | Pillar | What it covers |
|:--:|---|---|
| 🧱 | **Repository scaffolding** | Templates, conventions and starter structures for new projects |
| 🔐 | **Cybersecurity** | Password generation, entropy, authentication (2FA / FIDO2) and email security (SPF · DKIM · DMARC · ARC · BIMI) |
| ⚙️ | **Automation & CI** | GitHub Actions workflows, packaging (PyPI), builds (CMake) and 24/7 monitoring |
| 📚 | **Knowledge** | Educational material that turns complex security concepts into practical tools |

> The projects themselves live at the core, **[@gerivanc](https://github.com/gerivanc)**. STRUCTURA maps them, documents them and keeps the standard consistent across all of them.

---

## 🌌 The orbit

**10 projects · 4 orbits · 9 live web apps.** Every project has a live version and an open repository.

### 📅 Orbit · Everyday Productivity

| | Project | What it delivers | Stack | Try it | Repo |
|:--:|---|---|---|---|---|
| 📅 | **[Salve aí na sua Agenda](https://gerivan.me/#salveai)** | From a spoken “marca aí” to Google Calendar in seconds, on a live wall-calendar sheet. | JavaScript · PWA · 🇧🇷 PT-BR | [Live](https://salveai.gerivan.me/) | [Repo](https://github.com/gerivanc/salveai.gerivan.me) |
| 💬 | **[ZapDirect](https://gerivan.me/#zapdirect)** 🆕 | From a phone number to a WhatsApp chat — without saving the contact. | JavaScript · PWA | [Live](https://zap.gerivan.me/) | [Repo](https://github.com/gerivanc/ZapDirect) |

### 🛡️ Orbit · Domain, Email & Text Defense

| | Project | What it delivers | Stack | Try it | Repo |
|:--:|---|---|---|---|---|
| 🛰️ | **[DOMAIN X-RAY · url-status](https://gerivan.me/#domain-xray)** | A personal satellite that X-rays any domain and grades its security from A+ to F. | JavaScript · GitHub Actions | [Live](https://url-status.gerivan.me/) | [Repo](https://github.com/gerivanc/url-status) |
| 🔐 | **[MTA-STS · gerivan.me](https://gerivan.me/#mta-sts)** | The invisible gatekeeper that forces every email to @gerivan.me through an encrypted tunnel. | RFC 8461 · RFC 8460 | [Live](https://mta-sts.gerivan.me/) | [Repo](https://github.com/gerivanc/mta-sts.gerivan.me) |
| 👁️ | **[TXT.MAG](https://gerivan.me/#txt-mag)** | The X-ray for invisible text: reveals hidden prompts, Trojan Source and homoglyphs — and signs your texts invisibly. v1.0.6 also flags extraction loss (U+FFFD) from PDFs. | Python · JavaScript · PWA | [Live](https://txt-mag.gerivan.me/) | [Repo](https://github.com/gerivanc/TXT.MAG) |

### 🔑 Orbit · Password & Passphrase Lab

| | Project | What it delivers | Stack | Try it | Repo |
|:--:|---|---|---|---|---|
| 🧩 | **[XPhrase Generation v2.0.0](https://gerivan.me/#xphrase)** | Meaningful passphrases in Portuguese, English and German — with entropy measured to the decimal. | Python · JavaScript · PWA | [Live](https://xphrase.gerivan.me/xphrase.html) | [Repo](https://github.com/gerivanc/xphrase) |
| 🧬 | **[DNAPass Password Generator](https://gerivan.me/#dnapass)** | Passwords inspired by DNA nucleotide sequences, written in modern C++ — unique like every living being. | C++ · CMake · PWA | [Live](https://dnapass.gerivan.me/dnapass.html) | [Repo](https://github.com/gerivanc/dnapass-password-generator) |
| 🌐 | **[EntroPy Password Generator · Web](https://gerivan.me/#entropy-web)** | EntroPy in the browser: 20 ready-made modes, custom lengths and a live entropy meter. | JavaScript · Web | [Live](https://entropy.gerivan.me/entropyweb.html) | [Repo](https://github.com/gerivanc/entropy-password-web) |
| 🔒 | **[EntroPy Password Generator · CLI](https://gerivan.me/#entropy-cli)** | The project that started it all: a secure, customizable Python password generator for the terminal. | Python · CLI · PyPI | [PyPI](https://pypi.org/project/entropy-password-generator/) | [Repo](https://github.com/gerivanc/entropy-password-generator) |

### 🧠 Orbit · AI Visualization

| | Project | What it delivers | Stack | Try it | Repo |
|:--:|---|---|---|---|---|
| 🧠 | **[Transformers & Cyber Neural Network](https://gerivan.me/#neural-network)** | Two interactive visualizers that let you watch a neural network learn, live in the browser. | JavaScript · TensorFlow.js | [Live](https://transformers.gerivan.me/) | [Repo](https://github.com/gerivanc/transformers) |

> ⭐ If a project helps you, give it a star — it keeps ideas flowing!

---

## 🌐 The website

**[structura01.github.io/structura](https://structura01.github.io/structura/)** — published with GitHub Pages from the `docs/` folder of the `main` branch, in **English** (`index.html`) and **Portuguese** (`index-pt.html`).

It shares the design system of [gerivan.me](https://gerivan.me) and follows the same security rules:

- 🛡️ **Strict Content Security Policy**: no inline scripts or styles; only the site's own files run
- 🔤 **Self-hosted fonts** (SIL OFL): Orbitron, Atkinson Hyperlegible and JetBrains Mono — no third-party font requests
- 🚫 **No trackers, no cookies, no analytics**; display preferences stay in your browser
- ♿ **Accessibility**: text size A / A+ / A++, high-contrast mode, light/dark theme, animations off and full keyboard navigation (`T` theme · `L` language · `A` display options)

---

## 🗂️ Repository layout

```text
structura/
├── README.md            ← you are here
├── assets/              ← README artwork (orbit banner, logo)
├── docs/                ← GitHub Pages site
│   ├── index.html       ← English page
│   ├── index-pt.html    ← Portuguese page
│   ├── assets/          ← CSS, JS, favicons, Open Graph image
│   └── fonts/           ← self-hosted fonts + licenses (OFL)
└── extras/              ← brand material (GitHub bio, avatar, previews)
```

---

## 🧰 Stack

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

## 📬 Contact & license

- 🐙 Core: [github.com/gerivanc](https://github.com/gerivanc)
- 🛰️ Satellite: [github.com/structura01](https://github.com/structura01)
- 📫 Email: [ask@gerivan.me](mailto:ask@gerivan.me)
- 🌍 Brazil

Ideas, issues or collaborations are welcome — open an [issue](https://github.com/structura01/structura/issues) or send an email.

Content licensed under the **MIT License**. Fonts in `docs/fonts/` are distributed under the **SIL Open Font License** (license files included).

---

## 🇧🇷 Versão em português

### Estrutura primeiro. Código seguro sempre.

**STRUCTURA** é a conta satélite de [@gerivanc](https://github.com/gerivanc). Ela orbita os projetos principais e cuida da *estrutura* em volta deles: como os repositórios nascem, são documentados, testados e mantidos seguros.

| | Pilar | O que abrange |
|:--:|---|---|
| 🧱 | **Criação de repositórios** | Modelos, convenções e estruturas iniciais para novos projetos |
| 🔐 | **Cibersegurança** | Geração de senhas, entropia, autenticação (2FA / FIDO2) e segurança de e-mail (SPF · DKIM · DMARC · ARC · BIMI) |
| ⚙️ | **Automação e CI** | Workflows do GitHub Actions, empacotamento (PyPI), builds (CMake) e monitoramento 24/7 |
| 📚 | **Conhecimento** | Material educativo que transforma conceitos complexos de segurança em ferramentas práticas |

### 🌌 A órbita

**10 projetos · 4 órbitas · 9 apps web no ar.**

| Órbita | Projeto | O que entrega | Testar |
|---|---|---|---|
| 📅 Produtividade | **Salve aí na sua Agenda** | Do “marca aí” falado ao Google Agenda em segundos, numa folhinha de parede ao vivo. | [No ar](https://salveai.gerivan.me/) |
| 📅 Produtividade | **ZapDirect** 🆕 | Do número ao WhatsApp — sem salvar o contato na agenda. | [No ar](https://zap.gerivan.me/) |
| 🛡️ Defesa | **DOMAIN X-RAY · url-status** | Um satélite pessoal que faz o raio-X de qualquer domínio e dá nota de segurança de A+ a F. | [No ar](https://url-status.gerivan.me/) |
| 🛡️ Defesa | **MTA-STS · gerivan.me** | O porteiro invisível que obriga todo e-mail para @gerivan.me a passar por um túnel criptografado. | [No ar](https://mta-sts.gerivan.me/) |
| 🛡️ Defesa | **TXT.MAG** | O Raio-X do texto invisível: revela prompts ocultos, Trojan Source e homóglifos — e assina seus textos de forma invisível. A v1.0.6 também avisa de perda na extração (U+FFFD) em textos vindos de PDF. | [No ar](https://txt-mag.gerivan.me/) |
| 🔑 Senhas | **XPhrase Generation v2.0.0** | Frases-senha com sentido em português, inglês e alemão — com entropia medida até a casa decimal. | [No ar](https://xphrase.gerivan.me/xphrase.html) |
| 🔑 Senhas | **DNAPass Password Generator** | Senhas inspiradas nas sequências de nucleotídeos do DNA, em C++ moderno — únicas como cada ser vivo. | [No ar](https://dnapass.gerivan.me/dnapass.html) |
| 🔑 Senhas | **EntroPy Password Generator · Web** | O EntroPy no navegador: 20 modos prontos, tamanhos personalizados e medidor de entropia ao vivo. | [No ar](https://entropy.gerivan.me/entropyweb.html) |
| 🔑 Senhas | **EntroPy Password Generator · CLI** | O projeto que começou tudo: um gerador de senhas seguro e personalizável em Python, para o terminal. | [PyPI](https://pypi.org/project/entropy-password-generator/) |
| 🧠 IA | **Transformers & Cyber Neural Network** | Dois visualizadores interativos para ver uma rede neural aprender, ao vivo no navegador. | [No ar](https://transformers.gerivan.me/) |

Os repositórios de cada projeto estão no mapa em inglês, acima.

### 🌐 O site

**[structura01.github.io/structura/index-pt.html](https://structura01.github.io/structura/index-pt.html)**: publicado pelo GitHub Pages a partir da pasta `docs/` da branch `main`. Usa o mesmo sistema visual do [gerivan.me](https://gerivan.me): CSP rígida, fontes hospedadas no próprio site, nenhum rastreador ou cookie, e opções de acessibilidade (tamanho do texto, alto contraste, tema claro/escuro e animações desligáveis).

### 📬 Contato

[ask@gerivan.me](mailto:ask@gerivan.me) · [@gerivanc](https://github.com/gerivanc) · [@structura01](https://github.com/structura01). Conteúdo sob a **Licença MIT**.

---

<div align="center">
<sub>🛰️ STRUCTURA · orbiting <a href="https://github.com/gerivanc">@gerivanc</a> · <a href="https://gerivan.me">gerivan.me</a> · <a href="https://structura01.github.io/structura/">structura01.github.io/structura</a></sub>
</div>
