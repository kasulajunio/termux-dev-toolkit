#!/bin/bash
# System Info — Info completa do dispositivo
# Uso: bash sys-info.sh
C='\033[96m';V='\033[92m';A='\033[93m';X='\033[0m'
echo -e "${C}📊 SYS INFO — Fabio7X${X}\n"
echo -e "${V}👤 Usuário:${X}     $(whoami)"
echo -e "${V}🖥️  Host:${X}        $(hostname)"
echo -e "${V}💻 Sistema:${X}     $(uname -s) $(uname -r)"
echo -e "${V}⚙️  Arch:${X}        $(uname -m)"
echo -e "${V}📅 Data:${X}        $(date '+%d/%m/%Y %H:%M:%S')"
[ -f /proc/uptime ] && echo -e "${V}⏱️  Uptime:${X}      $(awk '{h=int($1/3600);m=int(($1%3600)/60);printf "%dh %dm",h,m}' /proc/uptime)"
[ -f /proc/meminfo ] && echo -e "${V}🧠 RAM:${X}         $(awk '/MemTotal/{t=$2}/MemAvailable/{a=$2}END{u=int((t-a)/1024);printf "%dMB / %dMB",u,int(t/1024)}' /proc/meminfo)"
IP=$(hostname -I 2>/dev/null|awk '{print $1}')
echo -e "${V}🌐 IP:${X}          ${IP:-N/A}"
echo -e "${V}🐍 Python:${X}      $(python3 --version 2>/dev/null||echo 'N/A')"
echo -e "${V}🔧 Git:${X}         $(git --version 2>/dev/null||echo 'N/A')"
echo -e "\n${A}[Fabio7X]${X}"