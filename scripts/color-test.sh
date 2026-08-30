#!/bin/bash
# Color Test — Testa cores do terminal
echo -e "\033[96m🎨 COLOR TEST — Fabio7X\033[0m\n"
echo "=== Cores Padrão ==="
for i in $(seq 0 7); do echo -en "\033[4${i}m  ${i}  \033[0m "; done; echo
for i in $(seq 0 7); do echo -en "\033[10${i}m  ${i}+ \033[0m "; done; echo; echo
echo "=== Texto ==="
echo -e "\033[31m Vermelho \033[32m Verde \033[33m Amarelo \033[34m Azul \033[35m Magenta \033[36m Ciano\033[0m"
echo -e "\033[91m Vermelho+ \033[92m Verde+ \033[93m Amarelo+ \033[94m Azul+ \033[95m Magenta+ \033[96m Ciano+\033[0m"; echo
echo "=== 256 Cores ==="
for i in $(seq 0 255); do printf "\033[48;5;%sm%3s \033[0m" $i $i; [ $(((i+1)%16)) -eq 0 ] && echo; done
echo -e "\n\033[93m[Fabio7X]\033[0m"