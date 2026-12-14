#!/usr/bin/env python3
"""Prüfsumme passend zur Browser-Funktion in skills/pulse-grundlagen/references/skript-muster.md.

Browser (JS):
  const h=s=>{let x=0n;for(const ch of s){x=(x*31n+BigInt(ch.codePointAt(0)))%1000000007n}return Number(x)};

Aufruf:
  python pruefsumme.py datei.txt        -> Prüfsumme des Dateiinhalts
  echo -n "text" | python pruefsumme.py -> Prüfsumme von stdin
"""
import sys

def pruefsumme(s: str) -> int:
    x = 0
    for ch in s:
        x = (x * 31 + ord(ch)) % 1_000_000_007
    return x

if __name__ == "__main__":
    text = open(sys.argv[1], encoding="utf-8").read() if len(sys.argv) > 1 else sys.stdin.read()
    print(pruefsumme(text))
