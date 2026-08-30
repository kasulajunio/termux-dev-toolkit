<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:00d9ff,100:764ba2&height=200&section=header&text=Termux%20Dev%20Toolkit&fontSize=40&fontColor=ffffff&animation=fadeIn&fontAlignY=35&desc=Scripts%20prontos%20para%20copiar%2C%20colar%20e%20usar&descSize=18&descAlignY=55" width="100%" />

# 🔧 Termux Dev Toolkit

[![Stars](https://img.shields.io/github/stars/kasulajunio/termux-dev-toolkit?style=social)](https://github.com/kasulajunio/termux-dev-toolkit)
[![License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Lang](https://img.shields.io/badge/Idioma-Portugu%C3%AAs-green)](README.md)

**Coleção de scripts prontos para Termux e Linux — automação, rede, segurança, produtividade.**
**Feito por devs brasileiros, para devs brasileiros. 🇧🇷**

</div>

---

## ⚡ Instalação Rápida

```bash
git clone https://github.com/kasulajunio/termux-dev-toolkit.git
cd termux-dev-toolkit
chmod +x scripts/*.sh scripts/*.py
pkg update && pkg install python git curl
pip install requests
```

---

## 📁 Scripts Disponíveis

### 🛡️ Segurança & Rede

- **`port-scanner.py`** — Scanner de portas rápido com detecção de serviços
- **`ip-lookup.py`** — Geolocalização e info de qualquer IP público
- **`password-gen.py`** — Gerador de senhas fortes com avaliação de força

### 🤖 Automação

- **`git-auto.sh`** — Git add + commit + push em um comando
- **`batch-rename.py`** — Renomeia arquivos em massa com padrões

### 📊 Sistema & Produtividade

- **`sys-info.sh`** — Info completa do dispositivo
- **`json-viewer.py`** — Visualiza JSON formatado e colorido no terminal

### 🎨 Visual & Fun

- **`hacker-dashboard.py`** — Dashboard estilo hacker com stats do sistema
- **`ascii-banner.py`** — Gera banners ASCII personalizados
- **`color-test.sh`** — Testa todas as 256 cores do terminal

---

## 🚀 Uso Rápido

```bash
python scripts/port-scanner.py 192.168.1.1
python scripts/hacker-dashboard.py
python scripts/ascii-banner.py "FABIO7X"
bash scripts/git-auto.sh "atualizando código"
bash scripts/sys-info.sh
```

---

## 🤝 Contribuir

1. Fork → Clone → Branch → Adicione em `scripts/` → PR
2. Scripts em Python ou Bash, comentários em português
3. Sem malware. Teste antes de enviar.

---

## 📜 Licença

MIT License — use, modifique e distribua livremente.

---

<div align="center">

**Feito com 🔥 por [Fabio7X](https://github.com/kasulajunio) | MIGABIO Studio**

⭐ Dê uma estrela se achou útil!

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:764ba2,100:00d9ff&height=100&section=footer" width="100%" />

</div>