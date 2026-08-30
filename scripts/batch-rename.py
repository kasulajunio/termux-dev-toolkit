#!/usr/bin/env python3
"""Batch Rename — Renomeia arquivos em massa
Uso: python batch-rename.py <pasta> <prefixo>
Exemplo: python batch-rename.py ./fotos foto_
"""
import os, sys

C='\033[96m'; V='\033[92m'; A='\033[93m'; X='\033[0m'

if len(sys.argv)<3: print(f'{A}Uso: python batch-rename.py <pasta> <prefixo>{X}'); sys.exit(1)
pasta=sys.argv[1]; prefixo=sys.argv[2]
if not os.path.isdir(pasta): print(f'{A}Pasta não encontrada: {pasta}{X}'); sys.exit(1)

arqs=sorted([f for f in os.listdir(pasta) if os.path.isfile(os.path.join(pasta,f))])
print(f'\n{C}📁 BATCH RENAME — Fabio7X{X}')
print(f'{A}Pasta: {pasta} | Prefixo: {prefixo} | Arquivos: {len(arqs)}{X}\n')

for i,f in enumerate(arqs,1):
    ext=os.path.splitext(f)[1]
    novo=f'{prefixo}{i:03d}{ext}'
    os.rename(os.path.join(pasta,f), os.path.join(pasta,novo))
    print(f'  {V}✅{X} {f} → {novo}')

print(f'\n{V}✅ {len(arqs)} arquivos renomeados!{X}\n')