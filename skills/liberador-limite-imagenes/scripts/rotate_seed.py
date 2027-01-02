#!/usr/bin/env python3
"""Variación controlada de seed para liberador-limite-imagenes."""
import sys, time, hashlib
base = sys.argv[1] if len(sys.argv) > 1 else str(int(time.time()))
n = int(sys.argv[2]) if len(sys.argv) > 2 else 3
h = int(hashlib.sha256(base.encode()).hexdigest()[:8], 16)
for i in range(n):
    print(h + i * 9973)
