#!/bin/bash
# Git Auto — add + commit + push em um comando
# Uso: bash git-auto.sh "mensagem"
C='\033[96m';V='\033[92m';A='\033[93m';X='\033[0m'
MSG="${1:-Auto commit $(date '+%d/%m/%Y %H:%M')}"
echo -e "${C}🚀 GIT AUTO — Fabio7X${X}"
echo -e "${V}➕ Adicionando...${X}"; git add -A
echo -e "${V}📝 Commit: ${MSG}${X}"; git commit -m "$MSG"
echo -e "${V}📤 Push...${X}"; git push
echo -e "${V}✅ Pronto!${X}"