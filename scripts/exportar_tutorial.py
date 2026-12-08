"""Genera tutorial/skills.json con el texto de cada skill, para que la guía arme los .zip.

Uso: python3 scripts/exportar_tutorial.py
"""
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
salida = {}
for carpeta in sorted((RAIZ / "skills").iterdir()):
    if not (carpeta / "SKILL.md").exists():
        continue
    archivos = {}
    for f in sorted(carpeta.rglob("*")):
        if f.is_file() and f.suffix in {".md", ".py"} and not f.name.startswith("test_") and "__pycache__" not in f.parts:
            archivos[f.relative_to(carpeta).as_posix()] = f.read_text(encoding="utf-8")
    salida[carpeta.name] = archivos
# Expediente sintético de práctica (solo el insumo, no las respuestas de la prueba)
caso = RAIZ / "evals" / "casos" / "S1-expediente-altamira.md"
salida["_casos"] = {caso.name: caso.read_text(encoding="utf-8")}
destino = RAIZ / "tutorial" / "skills.json"
destino.write_text(json.dumps(salida, ensure_ascii=False), encoding="utf-8")
print(destino, {k: list(v) for k, v in salida.items()})
