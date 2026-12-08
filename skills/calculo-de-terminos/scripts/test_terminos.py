"""Pruebas de la calculadora de términos. Correr: python3 -m unittest test_terminos.py"""
import unittest
from datetime import date

from terminos import Calendario, calcular, festivos, pascua, procesar_lote


class TestFestivos(unittest.TestCase):
    def test_pascua(self):
        self.assertEqual(pascua(2026), date(2026, 4, 5))
        self.assertEqual(pascua(2027), date(2027, 3, 28))

    def test_festivos_2026(self):
        esperados = {
            date(2026, 1, 1), date(2026, 1, 12), date(2026, 3, 23), date(2026, 4, 2),
            date(2026, 4, 3), date(2026, 5, 1), date(2026, 5, 18), date(2026, 6, 8),
            date(2026, 6, 15), date(2026, 6, 29), date(2026, 7, 20), date(2026, 8, 7),
            date(2026, 8, 17), date(2026, 10, 12), date(2026, 11, 2), date(2026, 11, 16),
            date(2026, 12, 8), date(2026, 12, 25),
        }
        self.assertEqual(set(festivos(2026)), esperados)


class TestTerminos(unittest.TestCase):
    def test_traslado_verbal_altamira(self):
        # Notificación personal el miércoles 19-ago-2026; traslado de 20 días.
        r = calcular(date(2026, 8, 19), 20)
        self.assertEqual(r["empieza_a_correr"], "2026-08-20")
        self.assertEqual(r["vence"], "2026-09-16")

    def test_cruza_vacancia_judicial(self):
        # Salta 20-dic a 10-ene y el festivo de Reyes trasladado al lunes 11-ene-2027.
        r = calcular(date(2026, 12, 15), 10)
        self.assertEqual(r["vence"], "2027-01-20")

    def test_administrativo_no_tiene_vacancia(self):
        r = calcular(date(2026, 12, 15), 10, modo="administrativo")
        self.assertEqual(r["vence"], "2026-12-30")

    def test_semana_santa_judicial(self):
        cal = Calendario("judicial")
        self.assertFalse(cal.es_habil(date(2027, 3, 23)))  # martes santo
        self.assertTrue(Calendario("administrativo").es_habil(date(2027, 3, 23)))

    def test_envio_electronico_suma_dos_dias(self):
        # Envío el viernes 4-sep-2026: se entiende notificado el martes 8; corre desde el 9.
        r = calcular(date(2026, 9, 4), 3, envio_electronico=True)
        self.assertEqual(r["notificacion_surtida"], "2026-09-08")
        self.assertEqual(r["empieza_a_correr"], "2026-09-09")
        self.assertEqual(r["vence"], "2026-09-11")

    def test_suspension(self):
        r = calcular(date(2026, 3, 2), 5, suspensiones=[(date(2026, 3, 4), date(2026, 3, 6))])
        self.assertEqual(r["vence"], "2026-03-12")

    def test_siempre_pide_verificar_suspensiones(self):
        r = calcular(date(2026, 8, 19), 1)
        self.assertTrue(any("suspensiones" in v for v in r["verificar"]))


class TestLote(unittest.TestCase):
    def test_lote_judicial_con_alertas_y_errores(self):
        enc = ["radicado", "Desde", "Días", "vence", "Cumplido"]
        filas = [
            {"radicado": "A", "Desde": "2026-08-19", "Días": "20", "vence": "", "Cumplido": ""},
            {"radicado": "B", "Desde": "19/08/2026", "Días": "20", "vence": "2026-09-15", "Cumplido": ""},
            {"radicado": "C", "Desde": "2026-08-19", "Días": "20", "vence": "", "Cumplido": "Sí"},
            {"radicado": "D", "Desde": "31/02/2026", "Días": "5", "vence": "", "Cumplido": ""},
            {"radicado": "", "Desde": "", "Días": "", "vence": "", "Cumplido": ""},
        ]
        campos, out = procesar_lote(filas, enc, hoy=date(2026, 9, 14))
        self.assertEqual(len(out), 4)  # la fila vacía se omite
        self.assertIn("alerta", campos)
        a, b, c, d = out
        self.assertEqual(a["vence"], "2026-09-16")
        self.assertEqual(a["alerta"], "VENCE EN 2 DÍAS HÁBILES")
        self.assertIn("suspensiones", a["verificar"])
        self.assertIn("2026-09-16", b["observacion"])  # la hoja tenía otra fecha
        self.assertEqual(c["alerta"], "CUMPLIDO")
        self.assertEqual(d["alerta"], "ERROR")

    def test_lote_peticiones_administrativo(self):
        enc = ["Fecha radicación", "dias", "modo"]
        filas = [{"Fecha radicación": "01/12/2026", "dias": "15", "modo": "Administrativo"}]
        _, out = procesar_lote(filas, enc, hoy=date(2026, 12, 23))
        self.assertEqual(out[0]["vence"], "2026-12-23")  # salta el festivo del 8 de diciembre, no la vacancia
        self.assertEqual(out[0]["alerta"], "VENCE HOY")
        _, out = procesar_lote(filas, enc, hoy=date(2026, 12, 24))
        self.assertEqual(out[0]["alerta"], "VENCIDO")

    def test_lote_sin_columnas_obligatorias(self):
        with self.assertRaises(ValueError):
            procesar_lote([{"x": "1"}], ["x"], hoy=date(2026, 1, 1))


if __name__ == "__main__":
    unittest.main()
