#!/usr/bin/env python3
"""Dashboard Hacker — Stats do sistema
Uso: python hacker-dashboard.py
"""
import os, platform, socket
from datetime import datetime

C='\033[96m'; V='\033[92m'; M='\033[95m'; A='\033[93m'; B='\033[1m'; X='\033[0m'

def ip():
    try: s=socket.socket(socket.AF_INET,socket.SOCK_DGRAM); s.connect(('8.8.8.8',80)); r=s.getsockname()[0]; s.close(); return r
    except: return '127.0.0.1'

def uptime():
    try:
        with open('/proc/uptime') as f: s=float(f.read().split()[0]); return f'{int(s//3600)}h {int((s%3600)//60)}m'
    except: return 'N/A'

def ram():
    try:
        with open('/proc/meminfo') as f: l=f.readlines(); t=int(l[0].split()[1])//1024; fr=int(l[1].split()[1])//1024; u=t-fr; return f'{u}MB / {t}MB ({u*100//t}%)'
    except: return 'N/A'

os.system('clear' if os.name!='nt' else 'cls')
print(f'''
{C}{B}
 ██╗  ██╗ █████╗  ██████╗██╗  ██╗███████╗██████╗
 ██║  ██║██╔══██╗██╔════╝██║ ██╔╝██╔════╝██╔══██╗
 ███████║███████║██║     █████╔╝ █████╗  ██████╔╝
 ██╔══██║██╔══██║██║     ██╔═██╗ ██╔══╝  ██╔══██╗
 ██║  ██║██║  ██║╚██████╗██║  ██╗███████╗██║  ██║
 ╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝
           D A S H B O A R D   v1.0{X}

{M}╔══════════════════════════════════════════╗{X}
{M}║{X}  {V}👤 Usuário:{X}    {os.environ.get('USER','hacker')}
{M}║{X}  {V}🖥️  Host:{X}       {socket.gethostname()}
{M}║{X}  {V}🌐 IP Local:{X}   {ip()}
{M}║{X}  {V}💻 Sistema:{X}    {platform.system()} {platform.machine()}
{M}║{X}  {V}⏱️  Uptime:{X}     {uptime()}
{M}║{X}  {V}🧠 RAM:{X}        {ram()}
{M}║{X}  {V}⚙️  CPUs:{X}       {os.cpu_count()}
{M}║{X}  {V}🕐 Data/Hora:{X}  {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}
{M}╚══════════════════════════════════════════╝{X}

{A}[Fabio7X — github.com/kasulajunio]{X}
''')