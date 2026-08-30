#!/usr/bin/env python3
"""Gerador de Senhas Fortes
Uso: python password-gen.py [tamanho] [quantidade]
Exemplo: python password-gen.py 16 5
"""
import random, string, sys

C='\033[96m'; V='\033[92m'; A='\033[93m'; X='\033[0m'

def gerar(tam=16):
    chars=string.ascii_letters+string.digits+'!@#$%&*+-='
    s=[random.choice(string.ascii_uppercase),random.choice(string.ascii_lowercase),random.choice(string.digits),random.choice('!@#$%&*+-=')]
    s+=[random.choice(chars) for _ in range(tam-4)]; random.shuffle(s); return ''.join(s)

def forca(s):
    sc=sum([len(s)>=12,len(s)>=16,any(c.isupper() for c in s),any(c.islower() for c in s),any(c.isdigit() for c in s),any(c in '!@#$%&*+-=' for c in s)])
    return ['🔴 Fraca','🟠 Razoável','🟡 Média','🟢 Boa','🔵 Forte','🟣 Muito Forte','💎 Excelente'][min(sc,6)]

tam=int(sys.argv[1]) if len(sys.argv)>1 else 16; qtd=int(sys.argv[2]) if len(sys.argv)>2 else 5
print(f'\n{C}🔐 PASSWORD GEN — Fabio7X | {tam} chars | {qtd} senhas{X}\n')
for i in range(qtd): s=gerar(tam); print(f'  {V}{i+1}.{X} {s}  {forca(s)}')
print(f'\n{A}💡 Use senhas diferentes para cada conta!{X}\n')