"""Genera dist/tablero-del-despacho.xlsx, para importar en Google Sheets.

El .xlsx no se guarda en el repositorio: se publica en cada versión de GitHub.

Uso: uv run --with openpyxl python scripts/crear_plantilla.py
"""
from pathlib import Path

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

SALIDA = Path(__file__).resolve().parent.parent / "dist" / "tablero-del-despacho.xlsx"
FILAS = 1000

TERMINOS = [
    ("radicado", 26, "despacho"), ("actuacion", 34, "despacho"), ("desde", 12, "despacho"),
    ("dias", 7, "despacho"), ("modo", 15, "despacho"), ("envio_electronico", 10, "despacho"),
    ("vence", 12, "claude"), ("alerta", 26, "claude"), ("alerta_al", 12, "claude"),
    ("cumplido", 10, "despacho"), ("responsable", 18, "despacho"), ("verificar", 48, "claude"),
    ("observacion", 40, "claude"), ("registrado_el", 13, "claude"),
]
PETICIONES = [
    ("radicado", 20, "entidad"), ("fecha_radicacion", 13, "entidad"), ("peticionario", 18, "entidad"),
    ("asunto", 40, "entidad"), ("tipo", 24, "claude"), ("dias", 7, "claude"), ("vence", 12, "claude"),
    ("alerta", 26, "claude"), ("alerta_al", 12, "claude"), ("prioridad", 13, "claude"),
    ("dependencia", 20, "claude"), ("respuesta_enviada", 11, "entidad"), ("verificar", 40, "claude"),
    ("observacion", 40, "claude"), ("clasificado_el", 13, "claude"),
]
FECHAS = {"desde", "vence", "alerta_al", "registrado_el", "fecha_radicacion", "clasificado_el"}

AZUL = PatternFill("solid", fgColor="DCE6F1")
GRIS = PatternFill("solid", fgColor="EDEDED")
COLORES = [("VENCIDO", "F4C7C3"), ("HOY", "FCE8B2"), ("EN 1 DÍA", "FFF2CC"),
           ("EN 2 DÍAS", "FFF2CC"), ("EN 3 DÍAS", "FFF2CC")]


def letra(cols, nombre):
    return chr(ord("A") + [c[0] for c in cols].index(nombre))


def hoja(wb, titulo, cols, listas):
    ws = wb.create_sheet(titulo)
    for i, (nombre, ancho, quien) in enumerate(cols, start=1):
        c = ws.cell(row=1, column=i, value=nombre)
        c.font = Font(bold=True)
        c.fill = AZUL if quien == "claude" else GRIS
        c.alignment = Alignment(vertical="center")
        col = c.column_letter
        ws.column_dimensions[col].width = ancho
        if nombre in FECHAS:
            for r in range(2, FILAS + 1):
                ws[f"{col}{r}"].number_format = "yyyy-mm-dd"
    ws.freeze_panes = "B2"
    for nombre, opciones in listas.items():
        col = letra(cols, nombre)
        dv = DataValidation(type="list", formula1='"' + ",".join(opciones) + '"', allow_blank=True)
        dv.add(f"{col}2:{col}{FILAS}")
        ws.add_data_validation(dv)
    a = letra(cols, "alerta")
    for texto, color in COLORES:
        ws.conditional_formatting.add(
            f"{a}2:{a}{FILAS}",
            FormulaRule(formula=[f'NOT(ISERROR(SEARCH("{texto}",{a}2)))'],
                        fill=PatternFill("solid", fgColor=color)))
    return ws


def main():
    wb = Workbook()
    wb.remove(wb.active)
    hoja(wb, "Terminos", TERMINOS,
         {"modo": ["judicial", "administrativo"], "envio_electronico": ["sí", "no"], "cumplido": ["sí", "no"]})
    hoja(wb, "Peticiones", PETICIONES,
         {"tipo": ["General", "Documentos e información", "Consulta"], "prioridad": ["PRIORITARIA", "NORMAL"],
          "respuesta_enviada": ["sí", "no"]})
    ins = wb.create_sheet("Instrucciones")
    ins.column_dimensions["A"].width = 110
    lineas = [
        ("Tablero del despacho (plugin Sustanciador)", True),
        ("", False),
        ("Encabezados grises: los llena el despacho o la entidad. Encabezados azules: los llena Claude.", False),
        ("No cambie los nombres de los encabezados: Claude ubica las columnas por su nombre.", False),
        ("Fechas en formato AAAA-MM-DD. En 'cumplido' y 'respuesta_enviada' escriba sí cuando esté hecho.", False),
        ("", False),
        ("Pestaña Terminos", True),
        ("Pídale a Claude: \"Registra en el tablero el traslado de 20 días del radicado X, notificado el 19 de "
         "agosto\" o \"¿Qué vence esta semana?\".", False),
        ("Claude calcula cada fecha con el programa del skill calculo-de-terminos y actualiza 'alerta' y "
         "'alerta_al' (fecha del cálculo).", False),
        ("La alerta no se actualiza sola: pídala cada vez o programe una tarea diaria en Claude.", False),
        ("", False),
        ("Pestaña Peticiones", True),
        ("La entidad registra radicado, fecha_radicacion, peticionario (o sus iniciales) y un asunto corto.", False),
        ("Pídale a Claude: \"Procesa la bandeja de peticiones\". Clasifica, prioriza y calcula el vencimiento "
         "(Ley 1755 de 2015, art. 14).", False),
        ("Si Claude solo tuvo el asunto y no el texto de la petición, la clasificación queda como provisional.",
         False),
        ("", False),
        ("Reglas", True),
        ("Claude solo agrega filas o llena celdas vacías; no borra filas. Las filas con radicado que empiece por "
         "EJEMPLO se ignoran.", False),
        ("No escriba nombres completos de partes en tutelas ni datos de salud o de menores: basta el radicado.",
         False),
        ("Las columnas 'verificar' y 'observacion' traen lo que hay que revisar a mano: suspensiones de términos, "
         "expediente al despacho y hora de cierre.", False),
    ]
    for i, (texto, negrita) in enumerate(lineas, start=1):
        c = ins.cell(row=i, column=1, value=texto)
        c.font = Font(bold=negrita, size=13 if i == 1 else 11)
        c.alignment = Alignment(wrap_text=True, vertical="top")
    SALIDA.parent.mkdir(parents=True, exist_ok=True)
    wb.save(SALIDA)
    print(SALIDA)


if __name__ == "__main__":
    main()
