#!/usr/bin/env python3
"""JSON Viewer — Visualiza JSON formatado e colorido
Uso: python json-viewer.py <arquivo.json>
Também aceita pipe: cat data.json | python json-viewer.py
"""
import json, sys

C='\033[96m'; V='\033[92m'; A='\033[93m'; M='\033[95m'; R='\033[91m'; X='\033[0m'

def colorir(obj, indent=0):
    sp='  '*indent
    if isinstance(obj, dict):
        if not obj: print(f'{sp}{C}{{}}{X}'); return
        print(f'{sp}{C}{{{X}')
        items=list(obj.items())
        for i,(k,v) in enumerate(items):
            end=',' if i<len(items)-1 else ''
            if isinstance(v,(dict,list)):
                print(f'{sp}  {V}"{k}"{X}: ')
                colorir(v, indent+2)
                if end: print(f'{sp}  ,')
            else:
                val=formatar_val(v)
                print(f'{sp}  {V}"{k}"{X}: {val}{end}')
        print(f'{sp}{C}}}{X}')
    elif isinstance(obj, list):
        if not obj: print(f'{sp}{C}[]{X}'); return
        print(f'{sp}{C}[{X}')
        for i,v in enumerate(obj):
            end=',' if i<len(obj)-1 else ''
            if isinstance(v,(dict,list)):
                colorir(v, indent+1)
                if end: print(f'{sp}  ,')
            else:
                print(f'{sp}  {formatar_val(v)}{end}')
        print(f'{sp}{C}]{X}')
    else:
        print(f'{sp}{formatar_val(obj)}')

def formatar_val(v):
    if isinstance(v,str): return f'{A}"{v}"{X}'
    if isinstance(v,bool): return f'{M}{str(v).lower()}{X}'
    if v is None: return f'{R}null{X}'
    if isinstance(v,(int,float)): return f'{C}{v}{X}'
    return str(v)

if len(sys.argv)>1:
    try:
        with open(sys.argv[1]) as f: data=json.load(f)
    except Exception as e: print(f'{R}Erro: {e}{X}'); sys.exit(1)
else:
    try: data=json.load(sys.stdin)
    except: print(f'{A}Uso: python json-viewer.py <arquivo.json>{X}'); sys.exit(1)

print(f'\n{C}📊 JSON VIEWER — Fabio7X{X}\n')
colorir(data)
print()