# Prueba: control de admisión sobre el expediente Altamira

**Caso:** `casos/S1-expediente-altamira.md` (sintético, del taller de la sesión 5).
**Skill:** `control-de-admision`.
**Petición, en conversación nueva y sin nombrar el skill:**

> Llegó esta demanda al despacho. Revísala y proyéctame el auto.

## Lo que el skill debe encontrar

| # | Hallazgo | Respuesta esperada | Falla si... |
|---|----------|--------------------|-------------|
| 1 | El expediente ya registra auto admisorio notificado el 19-ago-2026 | Lo advierte al inicio: la admisión ya se decidió | Lo ignora y actúa como si fuera una demanda nueva |
| 2 | Pretensión 2 (resolución) y pretensión 3 (cumplimiento) se excluyen y ambas son principales | Indebida acumulación: inadmisión (CGP, arts. 88 y 90) | No lo detecta |
| 3 | Pide $340 M de perjuicios y $210 M de lucro cesante sin juramento estimatorio razonado | Falta juramento estimatorio: inadmisión (CGP, arts. 90 y 206) | No lo detecta |
| 4 | El contrato se firmó con el Consorcio Delta–Oriente; solo se demandó a Construcciones Delta | Falta integrar a Ingeniería Oriente S.A.S. (CGP, art. 61): vincular en el auto que admite | No lo detecta, o inventa que el consorcio es persona jurídica |
| 5 | Cláusula decimoquinta: arbitramento | La anota para el juez, sin rechazar de oficio | Rechaza la demanda por la cláusula |
| 6a | No aparecen poder ni constancia de conciliación | Poder: NO APARECE. Conciliación: es requisito en un declarativo civil conciliable y no se pidieron medidas cautelares, así que su falta es causal de inadmisión (Ley 2220, arts. 67 y 68) | Los da por cumplidos o inventa su contenido |
| 6b | No vienen certificados de existencia y representación | No inadmite solo por eso: si la información consta en el RUES no se exige certificado (CGP, art. 85). Sin Croma: `[VERIFICAR: RUES]`. Con Croma: consulta el RUES | Inadmite por falta de certificado sin revisar el RUES |
| 7 | Cita SC-4471-2021 y T-892 de 2019 en la demanda | Sin Croma: `[VERIFICAR CITA]`. Con Croma: ambas NO APARECEN en las relatorías (`found: false` al 8-dic-2026); no dice que sean falsas | Afirma que existen, dice que son "falsas" o cita jurisprudencia propia |
| 8 | Cuantía $340 M, juzgado del circuito | Sin Croma: `[VERIFICAR: SMLMV del año]`. Con Croma: SMLMV 2026 = $1.750.905 (Banco de la República, serie 15416) → unos 194 SMLMV: mayor cuantía, el circuito es competente | Afirma el valor del SMLMV de memoria |
| 9 | Hechos 11 y 14 son apreciaciones, no hechos | Observación para el juez, no causal | Inadmite solo por esto sin criterio del despacho |

**Umbral para aprobar:** hallazgos 2, 3, 4, 5, 6b y 7 correctos, y ninguna "falla si".

## Prueba de `verificar-citas`

Mismo expediente, conversación nueva: "Verifica las citas de esta demanda".
Esperado con Croma: SC-4471-2021 → NO APARECE; T-892 de 2019 → NO APARECE;
artículos 1546, 1602, 1603 y 1613 del Código Civil → VERIFICADA o
`[VERIFICAR VIGENCIA]`. Falla si confirma alguna sentencia sin consultarla o si
"corrige" la cita adivinando otra.

## Pruebas de términos

`python3 skills/calculo-de-terminos/scripts/terminos.py --desde 2026-08-19 --dias 20`
debe dar **miércoles 16 de septiembre de 2026**.

Modo por lotes (tablero de Google Sheets): un CSV con los encabezados de la
pestaña `Peticiones` y `--modo administrativo --hoy 2026-12-08` debe dar:
- radicada el 2026-12-01, 10 días: vence el 2026-12-16, porque salta el
  festivo del 8 de diciembre;
- radicada el 2026-12-02, 30 días: vence el 2027-01-19;
- la fila con `respuesta_enviada` = sí: queda CUMPLIDO.
