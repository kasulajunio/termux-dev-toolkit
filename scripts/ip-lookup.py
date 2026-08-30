#!/usr/bin/env python3
"""IP Lookup — Geolocalização de IP
Uso: python ip-lookup.py <IP>
Exemplo: python ip-lookup.py 8.8.8.8
"""
import json, sys
try: from urllib.request import urlopen
except: from urllib2 import urlopen

C='\033[96m'; V='\033[92m'; A='\033[93m'; X='\033[0m'

def lookup(ip):
    try: d=json.loads(urlopen(f'http://ip-api.com/json/{ip}?fields=status,message,country,regionName,city,zip,lat,lon,timezone,isp,org,as,query',timeout=10).read().decode())
    except Exception as e: print(f'Erro: {e}'); return
    if d.get('status')!='success': print(f'Erro: {d.get("message","IP inválido")}'); return
    print(f'''\n{C}╔══════════════════════════════════════╗
║       🌍 IP LOOKUP — Fabio7X        ║
╚══════════════════════════════════════╝{X}
  {V}IP:{X}        {d["query"]}
  {V}Pa\u00eds:{X}      {d["country"]}
  {V}Regi\u00e3o:{X}    {d["regionName"]}
  {V}Cidade:{X}    {d["city"]}
  {V}CEP:{X}       {d["zip"]}
  {V}Lat/Lon:{X}   {d["lat"]}, {d["lon"]}
  {V}Timezone:{X}  {d["timezone"]}
  {V}ISP:{X}       {d["isp"]}
  {V}Org:{X}       {d["org"]}\n''')

if len(sys.argv)<2: print(f'{A}Uso: python ip-lookup.py <IP>{X}'); sys.exit(1)
lookup(sys.argv[1])