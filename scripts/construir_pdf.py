#!/usr/bin/env python3
"""Construye el PDF imprimible de la guía: dist/senal.pdf.

Requisitos: pandoc 3.1 o superior y el paquete de Python `typst`
(pip install typst). Las fuentes Inter se usan si están instaladas;
si no, typst usa sus fuentes incluidas.

Uso: python3 scripts/construir_pdf.py
"""
from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
GUIA = sorted((RAIZ / "guia").glob("[0-9][0-9]-*.md"))
PLANTILLAS = [
    "auditoria-de-atencion.md",
    "reinicio-7-dias.md",
    "planes-si-entonces.md",
    "dia.md",
    "radar-ia.md",
    "revision-semanal.md",
    "registro-de-envios.md",
]


def version() -> str:
    """Lee la versión más reciente del CHANGELOG."""
    changelog = RAIZ / "CHANGELOG.md"
    if changelog.exists():
        hallado = re.search(r"^## \[(\d+\.\d+\.\d+)\]", changelog.read_text("utf-8"), re.M)
        if hallado:
            return hallado.group(1)
    return "sin publicar"


def a_typst(archivos: list[Path], destino: Path) -> None:
    partes = []
    for archivo in archivos:
        resultado = subprocess.run(
            [
                "pandoc", str(archivo),
                "-f", "gfm", "-t", "typst",
                "--lua-filter", str(RAIZ / "pdf" / "enlaces.lua"),
            ],
            check=True, capture_output=True, text=True,
        )
        # Quita las líneas "→ Sigue con ..." que solo sirven en GitHub.
        cuerpo = "\n".join(
            linea for linea in resultado.stdout.splitlines()
            if not linea.startswith("→ Sigue con")
        )
        # Tablas a todo el ancho, para que las plantillas tengan espacio para escribir.
        cuerpo = re.sub(r"columns: (\d+),", r"columns: (1fr,) * \1,", cuerpo)
        partes.append(cuerpo)
    destino.write_text("\n\n".join(partes), "utf-8")


def main() -> int:
    if shutil.which("pandoc") is None:
        print("Falta pandoc: https://pandoc.org/installing.html", file=sys.stderr)
        return 1
    try:
        import typst
    except ImportError:
        print("Falta el paquete typst: pip install typst", file=sys.stderr)
        return 1

    archivos = GUIA + [RAIZ / "guia" / "referencias.md"]
    archivos += [RAIZ / "plantillas" / nombre for nombre in PLANTILLAS]

    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        a_typst(archivos, tmp_path / "cuerpo.typ")
        plantilla = (RAIZ / "pdf" / "senal.typ").read_text("utf-8")
        # El cuerpo se pega en la plantilla (no con #include) para que vea
        # las funciones blockquote y horizontalrule definidas ahí.
        cuerpo = (tmp_path / "cuerpo.typ").read_text("utf-8")
        documento = plantilla.replace("VERSION", version())
        documento = documento.replace('#include "cuerpo.typ"', cuerpo)
        (tmp_path / "senal.typ").write_text(documento, "utf-8")
        salida = RAIZ / "dist" / "senal.pdf"
        salida.parent.mkdir(exist_ok=True)
        typst.compile(str(tmp_path / "senal.typ"), output=str(salida))
    print(f"PDF listo: {salida.relative_to(RAIZ)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
