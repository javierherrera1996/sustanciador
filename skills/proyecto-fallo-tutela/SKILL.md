---
name: proyecto-fallo-tutela
description: Proyecta el fallo de primera instancia en una acción de tutela: ficha, procedencia, análisis del derecho y órdenes, sin sustituir al juez. Para sustanciar tutelas o proyectar sentencias.
---

# Proyecto de fallo de tutela

## 1. Cuándo usar este skill

Actívalo cuando haya que sustanciar una acción de tutela en primera instancia:
"proyecta el fallo", "sustancia esta tutela", "¿procede esta tutela?",
"prepara la sentencia de tutela".

No lo uses para: el auto que admite la tutela, la impugnación en segunda
instancia, incidentes de desacato, habeas corpus ni acciones populares o de
grupo. Si el escrito no es una acción de tutela, dilo y detente.

## 2. Regla de oro

**El precedente sale de una fuente, nunca de la memoria.** Toda sentencia que
aparezca en el proyecto debe venir de una de estas fuentes:
- el expediente o un documento adjunto;
- un texto que el usuario pegó;
- una consulta a la relatoría hecha en esta conversación con Croma
  (sección 10), con su enlace.

Donde haga falta un precedente que no tienes, escribe
`[VERIFICAR PRECEDENTE: <tema>]` y sigue.

## 3. Insumos mínimos

1. El escrito de tutela con sus anexos.
2. La respuesta de la accionada y de los vinculados, o la constancia de que no
   respondieron.
3. La fecha de presentación o de reparto.

Si falta (1), pídelo y no continúes. Si falta (2), pregunta si venció el
término para responder; no supongas silencio.

Las tutelas suelen traer datos de salud, de menores o de víctimas. Si el
expediente los trae, recuerda al inicio que la versión pública del fallo debe
anonimizarse.

## 4. Procedimiento

**Paso 1. Ficha.** Accionante, accionada, vinculados, derechos invocados,
hechos relevantes, pretensiones, qué respondió cada accionada y qué pruebas hay.

**Paso 2. Término para fallar.** La ley da diez (10) días desde la
presentación de la solicitud (Decreto 2591 de 1991, art. 29). Calcula el
vencimiento con el skill `calculo-de-terminos` y escribe
`[VERIFICAR: criterio del despacho sobre días hábiles y vacancia en tutela]`.

**Paso 3. Competencia.** Anota si el despacho es competente por el lugar donde
ocurre la vulneración o sus efectos, y si el reparto se hizo conforme a las
reglas vigentes. Si hay duda, escribe `[VERIFICAR COMPETENCIA Y REPARTO]`; no
declares falta de competencia sin que el juez lo decida.

**Paso 4. Procedencia.** Revisa uno por uno, con lo que muestra el expediente:
- Legitimación por activa (quién la presenta y en nombre de quién).
- Legitimación por pasiva (si la accionada es autoridad, o particular en los
  casos que permite la ley).
- Inmediatez (tiempo entre la vulneración y la tutela).
- Subsidiariedad: si existe otro medio de defensa judicial idóneo y eficaz, o
  si se alega perjuicio irremediable (Decreto 2591 de 1991, art. 6).
- Carencia actual de objeto: hecho superado o daño consumado.
- Juramento de no haber presentado otra tutela por los mismos hechos y
  derechos (Decreto 2591 de 1991, art. 37). Si hay indicios de que se
  presentó la misma tutela ante varios jueces, anótalo para el juez
  (actuación temeraria, art. 38); no lo concluyas tú.

Para cada requisito escribe CUMPLE, NO CUMPLE o DUDOSO, con la razón en una
línea y la pieza que lo soporta.

**Paso 5. Si la accionada no respondió.** Señálalo para el juez: puede tenerse
por ciertos los hechos (Decreto 2591 de 1991, art. 20). No lo apliques sin
marcarlo como decisión del juez.

**Paso 6. Fondo.** Para cada derecho invocado:
- qué hechos probados lo comprometen,
- qué respondió la accionada,
- qué precedente aportó el despacho, o qué candidatos salieron de la
  relatoría vía Croma (sección 10), o `[VERIFICAR PRECEDENTE: <tema>]`,
- conclusión propuesta en una frase.

**Paso 7. Opciones de decisión.** Presenta la opción que el análisis sostiene
y, si hay un requisito DUDOSO, la alternativa. Las opciones posibles son:
conceder, negar, declarar improcedente o declarar carencia actual de objeto.

**Paso 8. Órdenes.** Si se propone conceder, cada orden debe decir quién,
qué conducta concreta y en qué plazo. El fallo debe fijar un plazo perentorio
para cumplir, que no puede exceder de 48 horas (Decreto 2591 de 1991, art. 29).

## 5. Estructura del fallo proyectado

1. Encabezado: despacho, fecha `<<completar>>`, radicado, partes.
2. Antecedentes: hechos, pretensiones, trámite, respuestas.
3. Consideraciones: competencia, problema jurídico, procedencia, análisis del
   caso concreto.
4. Decisión: "RESUELVE", con numerales.
5. Notificación, término para impugnar (tres días después de la notificación)
   y remisión a la Corte Constitucional para eventual revisión si no se impugna.
6. Bloque de firma **en blanco**.

## 6. Criterios del despacho

> Complete esta sección con la práctica de su despacho.

- Cómo formula el despacho el problema jurídico: `<<completar>>`
- Plazo que suele dar para cumplir según el tipo de orden: `<<completar>>`
- Vinculaciones que siempre revisa (por ejemplo, EPS, ADRES, superintendencias):
  `<<completar>>`
- Extensión máxima del fallo: `<<completar>>`
- Decisiones que siempre toma el juez y nunca el sustanciador: `<<completar>>`

## 7. Reglas de estilo

- Frase corta y voz activa. El accionante debe poder entender la decisión.
- Las órdenes se redactan en imperativo, con sujeto, conducta y plazo.
- No se transcriben los escritos de las partes: se resumen.
- Prohibidas: "brilla por su ausencia", "a todas luces", "es de público
  conocimiento".

## 8. Prohibiciones

1. No decidas: proyecta y presenta opciones.
2. No cites sentencias de memoria, ni por número, fecha o magistrado ponente.
3. No apliques la presunción de veracidad sin marcarla para el juez.
4. No inventes hechos, fechas, diagnósticos ni respuestas de las partes.
5. No calcules términos de cabeza.
6. No completes la firma ni des el fallo por proferido.

## 9. Formato de salida

**Bloque 1. Ficha y tabla de procedencia**

| Requisito | Estado | Razón | Pieza |
|-----------|--------|-------|-------|

**Bloque 2. Proyecto de fallo**, con la estructura de la sección 5.

**Bloque 3. Para decisión del juez**: requisitos DUDOSOS, presunción de
veracidad si aplica, precedentes por verificar y todos los `[VERIFICAR: ...]`
abiertos. Al final, la nota de uso de IA:

"Proyecto elaborado con apoyo de IA generativa (`<<herramienta, modelo y
empresa>>`), skill proyecto-fallo-tutela, el `<<fecha>>`. Propósito:
sustanciación y proyección del fallo. Revisado por: `<<nombre y cargo>>`."

## 10. Con Croma y Google Sheets (opcional)

Si el conector **Croma** está activo, úsalo así:

| Qué | Herramienta de Croma | Cómo |
|-----|----------------------|------|
| Precedente | `corte_constitucional_rulings_search` (tipo `T` o `SU`, palabras del problema jurídico) | Propón hasta cinco candidatas con número, fecha, ponente, síntesis de la relatoría y enlace. Lee la sentencia con `corte_constitucional_ruling` antes de citar un pasaje. El despacho elige cuáles usa |
| Citas del escrito y de la respuesta | skill `verificar-citas` | Antes de usarlas en el proyecto |
| Otras tutelas del accionante | `rama_judicial_cases_by_document` | **Solo si el juez lo pide expresamente.** Lista los radicados de tutela contra la misma accionada, para el bloque 3. No concluyas temeridad |
| Afiliación en salud | `adres_affiliation_status` | **Solo si el juez lo pide expresamente**, para saber a qué EPS vincular |
| Entidad accionada | `sigep_entities_search` (pública) o `rues_entity_by_nit` (privada) | Nombre exacto, NIT y datos de contacto para vincular y notificar |
| Texto de una norma | `sidn_norms_search` | Artículo exacto, con enlace y alertas de vigencia (`related`) |

Reglas para Croma:
- Cada dato lleva su fuente: base, fecha de corte (`as_of`) y enlace.
- Las consultas por documento de identidad se hacen solo a pedido expreso.
  Sus resultados no se copian en la versión pública del fallo.
- Si Croma falla, sigue sin él y deja los `[VERIFICAR: ...]`.

**Google Sheets.** Si el despacho tiene el tablero de vencimientos (skill
`calculo-de-terminos`), ofrece registrar:
- el vencimiento para fallar (diez días);
- después del fallo, el término de impugnación (tres días desde la
  notificación).

El plazo de cumplimiento de 48 horas no se registra como días hábiles:
anótalo en `observacion`.
