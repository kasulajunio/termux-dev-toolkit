#!/usr/bin/env python3
"""Scanner de Portas Rápido
Uso: python port-scanner.py <IP> [inicio-fim]
Exemplo: python port-scanner.py 192.168.1.1 1-1000
"""
import socket, sys, threading
from datetime import datetime

V='\033[92m'; R='\033[91m'; A='\033[93m'; C='\033[96m'; X='\033[0m'
SVC={21:'FTP',22:'SSH',23:'Telnet',25:'SMTP',53:'DNS',80:'HTTP',110:'POP3',143:'IMAP',443:'HTTPS',445:'SMB',3306:'MySQL',3389:'RDP',5432:'PostgreSQL',5900:'VNC',6379:'Redis',8080:'HTTP-Alt',8443:'HTTPS-Alt',27017:'MongoDB'}
open_ports=[]; lock=threading.Lock()

def scan(ip,p):
    try:
        s=socket.socket(socket.AF_INET,socket.SOCK_STREAM);s.settimeout(1)
        if s.connect_ex((ip,p))==0:
            svc=SVC.get(p,'?')
            with lock: open_ports.append((p,svc)); print(f'  {V}[ABERTA]{X} {C}{p}{X} — {svc}')
        s.close()
    except: pass

if len(sys.argv)<2: print(f'{A}Uso: python port-scanner.py <IP> [1-1024]{X}'); sys.exit(1)
alvo=sys.argv[1]; rng=sys.argv[2] if len(sys.argv)>2 else '1-1024'; a,b=map(int,rng.split('-'))
print(f'\n{C}╔══════════════════════════════════════╗\n║     🔍 PORT SCANNER — Fabio7X       ║\n║  Alvo: {alvo}\n║  Portas: {a}-{b}\n╚══════════════════════════════════════╝{X}\n')
t0=datetime.now(); ts=[]
for p in range(a,b+1):
    t=threading.Thread(target=scan,args=(alvo,p)); ts.append(t); t.start()
    if len(ts)>=100:
        for t in ts: t.join()
        ts=[]
for t in ts: t.join()
print(f'\n{V}✅ Pronto! {len(open_ports)} portas abertas em {(datetime.now()-t0).total_seconds():.1f}s{X}\n')