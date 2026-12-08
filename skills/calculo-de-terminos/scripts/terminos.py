#!/usr/bin/env python3
"""Calculadora de términos en días hábiles para Colombia.

Cuenta días hábiles a partir de una notificación o radicación, saltando
sábados, domingos y festivos (Ley 51 de 1983 y festivos religiosos). En modo
judicial salta además la vacancia judicial colectiva (20 de diciembre a 10 de
enero) y los días lunes a miércoles de Semana Santa.

Solo usa la biblioteca estándar: corre en la ejecución de código de Claude.ai,
en Claude Code o en cualquier Python 3.9+.

Ejemplos:
  python3 terminos.py --desde 2026-08-19 --dias 20
  python3 terminos.py --desde 2026-08-19 --dias 20 --envio-electronico
  python3 terminos.py --desde 2026-12-15 --dias 15 --modo administrativo
  python3 terminos.py --desde 2026-03-02 --dias 10 --suspension 2026-03-04:2026-03-06
  python3 terminos.py --festivos 2027
  python3 terminos.py --lote vencimientos.csv --hoy 2026-12-08

Modo por lotes (--lote): lee un CSV con encabezados, por ejemplo exportado de
una hoja de Google Sheets. Columnas reconocidas (mayúsculas y tildes no
importan): desde (o fecha, fecha_notificacion, fecha_radicacion, fecha_envio),
dias (o dias_habiles, termino), modo, envio_electronico y cumplido (o
respuesta_enviada). Las demás columnas se copian sin cambios. Fechas en
AAAA-MM-DD o DD/MM/AAAA.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
import unicodedata
from datetime import date, timedelta

DIAS_SEMANA = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
         "septiembre", "octubre", "noviembre", "diciembre"]


def pascua(anio: int) -> date:
    """Domingo de Pascua (algoritmo gregoriano anónimo)."""
    a = anio % 19
    b, c = divmod(anio, 100)
    d, e = divmod(b, 4)
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = divmod(c, 4)
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    mes, dia = divmod(h + l - 7 * m + 114, 31)
    return date(anio, mes, dia + 1)


def _lunes_siguiente(d: date) -> date:
    """El mismo día si es lunes; si no, el lunes siguiente (Ley 51 de 1983)."""
    return d + timedelta(days=(7 - d.weekday()) % 7)


def festivos(anio: int) -> dict[date, str]:
    """Festivos nacionales de Colombia para un año."""
    out: dict[date, str] = {}
    for mes, dia, nombre in [
        (1, 1, "Año Nuevo"),
        (5, 1, "Día del Trabajo"),
        (7, 20, "Día de la Independencia"),
        (8, 7, "Batalla de Boyacá"),
        (12, 8, "Inmaculada Concepción"),
        (12, 25, "Navidad"),
    ]:
        out[date(anio, mes, dia)] = nombre
    for mes, dia, nombre in [
        (1, 6, "Reyes Magos"),
        (3, 19, "San José"),
        (6, 29, "San Pedro y San Pablo"),
        (8, 15, "Asunción de la Virgen"),
        (10, 12, "Día de la Raza"),
        (11, 1, "Todos los Santos"),
        (11, 11, "Independencia de Cartagena"),
    ]:
        out[_lunes_siguiente(date(anio, mes, dia))] = nombre
    p = pascua(anio)
    out[p - timedelta(days=3)] = "Jueves Santo"
    out[p - timedelta(days=2)] = "Viernes Santo"
    out[p + timedelta(days=43)] = "Ascensión del Señor"
    out[p + timedelta(days=64)] = "Corpus Christi"
    out[p + timedelta(days=71)] = "Sagrado Corazón"
    return out


class Calendario:
    def __init__(self, modo: str = "judicial", suspensiones: list[tuple[date, date]] | None = None,
                 vacancia: bool = True, semana_santa: bool = True):
        if modo not in ("judicial", "administrativo"):
            raise ValueError("modo debe ser 'judicial' o 'administrativo'")
        self.modo = modo
        self.suspensiones = suspensiones or []
        self.vacancia = vacancia and modo == "judicial"
        self.semana_santa = semana_santa and modo == "judicial"
        self._cache: dict[int, dict[date, str]] = {}

    def _festivos(self, anio: int) -> dict[date, str]:
        if anio not in self._cache:
            self._cache[anio] = festivos(anio)
        return self._cache[anio]

    def motivo_inhabil(self, d: date) -> str | None:
        """Por qué el día no es hábil, o None si es hábil."""
        for ini, fin in self.suspensiones:
            if ini <= d <= fin:
                return "suspensión de términos indicada por el usuario"
        if d.weekday() == 5:
            return "sábado"
        if d.weekday() == 6:
            return "domingo"
        nombre = self._festivos(d.year).get(d)
        if nombre:
            return f"festivo: {nombre}"
        if self.vacancia and ((d.month == 12 and d.day >= 20) or (d.month == 1 and d.day <= 10)):
            return "vacancia judicial colectiva (20 dic – 10 ene)"
        if self.semana_santa:
            p = pascua(d.year)
            if p - timedelta(days=6) <= d <= p - timedelta(days=4):
                return "Semana Santa (vacancia judicial)"
        return None

    def es_habil(self, d: date) -> bool:
        return self.motivo_inhabil(d) is None

    def contar(self, desde: date, dias: int) -> tuple[list[date], list[tuple[date, str]]]:
        """Cuenta `dias` hábiles empezando el día siguiente a `desde`.

        Devuelve los días contados y los inhábiles saltados con su motivo.
        """
        if dias < 1:
            raise ValueError("el número de días debe ser 1 o más")
        contados: list[date] = []
        saltados: list[tuple[date, str]] = []
        d = desde
        while len(contados) < dias:
            d += timedelta(days=1)
            motivo = self.motivo_inhabil(d)
            if motivo:
                saltados.append((d, motivo))
            else:
                contados.append(d)
        return contados, saltados


def fecha_larga(d: date) -> str:
    return f"{DIAS_SEMANA[d.weekday()]} {d.day} de {MESES[d.month - 1]} de {d.year}"


def calcular(desde: date, dias: int, modo: str = "judicial", envio_electronico: bool = False,
             suspensiones: list[tuple[date, date]] | None = None, vacancia: bool = True,
             semana_santa: bool = True) -> dict:
    cal = Calendario(modo, suspensiones, vacancia, semana_santa)
    resultado: dict = {
        "modo": modo,
        "fecha_inicial": desde.isoformat(),
        "dias_habiles": dias,
        "envio_electronico": envio_electronico,
    }
    verificar: list[str] = []
    corto: list[str] = []
    notificacion = desde
    saltados_total: list[tuple[date, str]] = []
    if envio_electronico:
        dias_notif, salt = cal.contar(desde, 2)
        notificacion = dias_notif[-1]
        saltados_total += salt
        verificar.append(
            "[VERIFICAR: fecha del acuse de recibo o de la constancia de acceso del destinatario "
            "al mensaje; la notificación por mensaje de datos se entiende hecha dos días hábiles "
            "después del envío (Ley 2213 de 2022, art. 8)]"
        )
        corto.append("acuse de recibo (Ley 2213, art. 8)")
    elif not cal.es_habil(desde):
        verificar.append(
            f"[VERIFICAR: la fecha inicial ({desde.isoformat()}) es inhábil "
            f"({cal.motivo_inhabil(desde)}); confirme la fecha real de notificación o radicación]"
        )
        corto.append("fecha inicial inhábil")
    contados, saltados = cal.contar(notificacion, dias)
    saltados_total += saltados
    vence = contados[-1]
    resultado.update({
        "notificacion_surtida": notificacion.isoformat(),
        "empieza_a_correr": contados[0].isoformat(),
        "vence": vence.isoformat(),
        "vence_texto": fecha_larga(vence),
        "dias_contados": [{"n": i + 1, "fecha": d.isoformat(), "dia": DIAS_SEMANA[d.weekday()]}
                          for i, d in enumerate(contados)],
        "inhabiles_saltados": [{"fecha": d.isoformat(), "motivo": m} for d, m in saltados_total],
    })
    verificar.append(
        f"[VERIFICAR: suspensiones de términos ordenadas por el Consejo Superior de la Judicatura, "
        f"el tribunal, la entidad o el despacho entre {contados[0].isoformat()} y {vence.isoformat()}]"
    )
    corto.append("suspensiones de términos")
    if modo == "judicial":
        verificar.append(
            "[VERIFICAR: si el expediente estuvo al despacho durante el término, porque mientras "
            "tanto no corren términos (CGP, art. 118)]"
        )
        corto.append("expediente al despacho (CGP, art. 118)")
        if not vacancia:
            verificar.append("[VERIFICAR: se calculó SIN vacancia judicial colectiva, como pidió el usuario]")
            corto.append("calculado sin vacancia")
    verificar.append("[VERIFICAR: hora de cierre del despacho o de la entidad el último día]")
    corto.append("hora de cierre")
    resultado["verificar"] = verificar
    resultado["verificar_corto"] = corto
    return resultado


# ---------------------------------------------------------------- lotes

ALIAS = {
    "desde": {"desde", "fecha", "fecha_notificacion", "fecha_radicacion", "fecha_envio"},
    "dias": {"dias", "dias_habiles", "termino"},
    "modo": {"modo"},
    "envio_electronico": {"envio_electronico", "envio", "electronico"},
    "cumplido": {"cumplido", "respuesta_enviada"},
    "vence": {"vence"},
}
SI = {"si", "x", "true", "1", "yes", "cumplido", "enviada", "enviado"}
COLUMNAS_CALCULADAS = ["notificacion_surtida", "empieza_a_correr", "vence", "vence_texto",
                       "habiles_restantes", "alerta", "verificar", "observacion"]


def _clave(txt: str) -> str:
    t = unicodedata.normalize("NFKD", (txt or "").strip().lower())
    t = "".join(c for c in t if not unicodedata.combining(c))
    return "_".join(t.replace("-", " ").split())


def fecha_flexible(txt: str) -> date:
    """AAAA-MM-DD o DD/MM/AAAA (formato colombiano). Nada más, para no adivinar."""
    t = (txt or "").strip()
    try:
        return date.fromisoformat(t)
    except ValueError:
        pass
    partes = t.replace("-", "/").split("/")
    if len(partes) == 3 and len(partes[2]) == 4:
        d, m, a = (int(x) for x in partes)
        return date(a, m, d)
    raise ValueError(f"fecha inválida '{t}' (use AAAA-MM-DD o DD/MM/AAAA)")


def habiles_restantes(cal: "Calendario", hoy: date, vence: date) -> int | None:
    """Días hábiles después de hoy y hasta el vencimiento, inclusive. None si ya venció."""
    if vence < hoy:
        return None
    n, d = 0, hoy
    while d < vence:
        d += timedelta(days=1)
        if cal.es_habil(d):
            n += 1
    return n


def procesar_lote(filas: list[dict], encabezados: list[str], hoy: date, modo_defecto: str = "judicial",
                  suspensiones: list[tuple[date, date]] | None = None, vacancia: bool = True,
                  semana_santa: bool = True) -> tuple[list[str], list[dict]]:
    """Calcula el vencimiento de cada fila. Una fila con error no detiene el lote."""
    mapa: dict[str, str] = {}
    for h in encabezados:
        k = _clave(h)
        for canon, alias in ALIAS.items():
            if k in alias and canon not in mapa:
                mapa[canon] = h
    if "desde" not in mapa or "dias" not in mapa:
        raise ValueError("el CSV necesita una columna de fecha (desde) y una de días (dias)")
    salida = list(encabezados) + [c for c in COLUMNAS_CALCULADAS if c not in encabezados]
    out = []
    for fila in filas:
        r = dict(fila)
        for c in COLUMNAS_CALCULADAS:
            if c != "vence" or c not in r:
                r[c] = ""
        vence_hoja = (fila.get(mapa["vence"], "") if "vence" in mapa else "").strip()
        if not any((v or "").strip() for v in fila.values()):
            continue
        try:
            if "cumplido" in mapa and _clave(fila.get(mapa["cumplido"], "")) in SI:
                r["alerta"] = "CUMPLIDO"
                out.append(r)
                continue
            desde = fecha_flexible(fila.get(mapa["desde"], ""))
            dias = int(float((fila.get(mapa["dias"], "") or "").strip()))
            if dias < 1:
                raise ValueError("los días deben ser 1 o más")
            modo = _clave(fila.get(mapa["modo"], "")) if "modo" in mapa else ""
            modo = modo or modo_defecto
            if modo not in ("judicial", "administrativo"):
                raise ValueError(f"modo desconocido '{modo}' (judicial o administrativo)")
            envio = "envio_electronico" in mapa and _clave(fila.get(mapa["envio_electronico"], "")) in SI
            res = calcular(desde, dias, modo, envio, suspensiones, vacancia, semana_santa)
            vence = date.fromisoformat(res["vence"])
            cal = Calendario(modo, suspensiones, vacancia, semana_santa)
            faltan = habiles_restantes(cal, hoy, vence)
            r.update({
                "notificacion_surtida": res["notificacion_surtida"],
                "empieza_a_correr": res["empieza_a_correr"],
                "vence": res["vence"],
                "vence_texto": res["vence_texto"],
                "habiles_restantes": "" if faltan is None else str(faltan),
                "alerta": ("VENCIDO" if faltan is None else "VENCE HOY" if faltan == 0
                           else f"VENCE EN {faltan} DÍA HÁBIL" if faltan == 1
                           else f"VENCE EN {faltan} DÍAS HÁBILES"),
                "verificar": "; ".join(res["verificar_corto"]),
            })
            if vence_hoja:
                try:
                    if fecha_flexible(vence_hoja) != vence:
                        r["observacion"] = f"la hoja decía {vence_hoja}; el cálculo da {res['vence']}"
                except ValueError:
                    r["observacion"] = f"la hoja decía '{vence_hoja}'; el cálculo da {res['vence']}"
        except (ValueError, TypeError) as e:
            r["alerta"] = "ERROR"
            r["observacion"] = str(e)
        out.append(r)
    return salida, out


def _fecha(txt: str) -> date:
    try:
        return date.fromisoformat(txt)
    except ValueError:
        raise argparse.ArgumentTypeError(f"fecha inválida '{txt}': use el formato AAAA-MM-DD")


def _rango(txt: str) -> tuple[date, date]:
    partes = txt.split(":")
    if len(partes) == 1:
        d = _fecha(partes[0])
        return d, d
    if len(partes) == 2:
        ini, fin = _fecha(partes[0]), _fecha(partes[1])
        if fin < ini:
            raise argparse.ArgumentTypeError(f"rango invertido '{txt}'")
        return ini, fin
    raise argparse.ArgumentTypeError(f"suspensión inválida '{txt}': use AAAA-MM-DD o AAAA-MM-DD:AAAA-MM-DD")


def imprimir(r: dict) -> None:
    print(f"Modo: {r['modo']}")
    print(f"Fecha inicial: {r['fecha_inicial']}" + (" (envío por mensaje de datos)" if r["envio_electronico"] else ""))
    if r["envio_electronico"]:
        print(f"Notificación surtida: {r['notificacion_surtida']}")
    print(f"Término: {r['dias_habiles']} días hábiles")
    print(f"Empieza a correr: {r['empieza_a_correr']}")
    print(f"VENCE: {r['vence_texto']} ({r['vence']})")
    print()
    print("Días contados:")
    for x in r["dias_contados"]:
        print(f"  {x['n']:>3}. {x['fecha']} ({x['dia']})")
    if r["inhabiles_saltados"]:
        print("Días inhábiles saltados:")
        for x in r["inhabiles_saltados"]:
            print(f"   -  {x['fecha']}: {x['motivo']}")
    print()
    for v in r["verificar"]:
        print(v)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Calcula términos en días hábiles (Colombia).")
    ap.add_argument("--desde", type=_fecha, help="fecha de notificación, radicación o envío (AAAA-MM-DD)")
    ap.add_argument("--dias", type=int, help="número de días hábiles del término")
    ap.add_argument("--modo", choices=["judicial", "administrativo"], default="judicial",
                    help="judicial: salta vacancia y Semana Santa; administrativo: solo fines de semana y festivos")
    ap.add_argument("--envio-electronico", action="store_true",
                    help="la fecha es el envío de una notificación personal por mensaje de datos (Ley 2213, art. 8)")
    ap.add_argument("--suspension", type=_rango, action="append", default=[],
                    help="días sin términos, AAAA-MM-DD o AAAA-MM-DD:AAAA-MM-DD (se puede repetir)")
    ap.add_argument("--sin-vacancia", action="store_true", help="no saltar la vacancia judicial colectiva")
    ap.add_argument("--sin-semana-santa", action="store_true", help="no saltar lunes a miércoles santos")
    ap.add_argument("--festivos", type=int, metavar="AÑO", help="lista los festivos de un año y termina")
    ap.add_argument("--json", action="store_true", help="salida en JSON")
    ap.add_argument("--lote", metavar="CSV", help="calcula cada fila de un CSV ('-' para leer de la entrada estándar)")
    ap.add_argument("--hoy", type=_fecha, help="fecha de corte para días restantes en --lote (por defecto, hoy)")
    a = ap.parse_args(argv)

    if a.lote:
        fuente = sys.stdin if a.lote == "-" else open(a.lote, encoding="utf-8-sig", newline="")
        with fuente:
            lector = csv.DictReader(fuente)
            filas = list(lector)
            encabezados = lector.fieldnames or []
        hoy = a.hoy or date.today()
        try:
            campos, salida = procesar_lote(filas, encabezados, hoy, a.modo, a.suspension,
                                           not a.sin_vacancia, not a.sin_semana_santa)
        except ValueError as e:
            ap.error(str(e))
        if a.json:
            print(json.dumps({"calculado_al": hoy.isoformat(), "filas": salida}, ensure_ascii=False, indent=1))
        else:
            w = csv.DictWriter(sys.stdout, fieldnames=campos, lineterminator="\n")
            w.writeheader()
            w.writerows(salida)
            print(f"# calculado al {hoy.isoformat()}; verifique siempre las columnas 'verificar' y 'observacion'",
                  file=sys.stderr)
        return 0

    if a.festivos:
        fs = sorted(festivos(a.festivos).items())
        if a.json:
            print(json.dumps([{"fecha": d.isoformat(), "nombre": n} for d, n in fs], ensure_ascii=False, indent=1))
        else:
            for d, n in fs:
                print(f"{d.isoformat()}  {DIAS_SEMANA[d.weekday()]:<9}  {n}")
        return 0
    if a.desde is None or a.dias is None:
        ap.error("se requieren --desde y --dias (o --festivos AÑO)")
    if a.dias < 1:
        ap.error("--dias debe ser 1 o más")

    r = calcular(a.desde, a.dias, a.modo, a.envio_electronico, a.suspension,
                 not a.sin_vacancia, not a.sin_semana_santa)
    if a.json:
        print(json.dumps(r, ensure_ascii=False, indent=1))
    else:
        imprimir(r)
    return 0


if __name__ == "__main__":
    sys.exit(main())
