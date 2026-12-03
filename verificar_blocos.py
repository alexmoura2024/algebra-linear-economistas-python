"""Executa cada bloco em processo independente; falha se algum sair com erro."""
from pathlib import Path
import os, subprocess, sys, csv, hashlib
root=Path(__file__).resolve().parent
with (root/'manifesto_blocos.csv').open(newline='',encoding='utf-8') as f:
    rows=list(csv.DictReader(f))
assert len(rows)==26
for r in rows:
    p=root/r['arquivo']
    assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256'], p
    result=subprocess.run([sys.executable,str(p)],cwd=root,env={**os.environ,'MPLBACKEND':'Agg','OPENBLAS_NUM_THREADS':'1'},capture_output=True,text=True,timeout=60)
    if result.returncode:
        print(result.stdout,result.stderr)
        raise SystemExit(f'Falha: {p}')
    print(f"OK {r['arquivo']}")
print(f'{len(rows)}/{len(rows)} blocos aprovados')
