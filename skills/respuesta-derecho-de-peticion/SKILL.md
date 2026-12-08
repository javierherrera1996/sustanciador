---
name: respuesta-derecho-de-peticion
description: Clasifica derechos de petición, calcula su vencimiento (Ley 1755 de 2015) y proyecta la respuesta, una a una o en lote desde Google Sheets. Para entidades que tramitan PQRSD.
---

# Respuesta a derecho de petición

## 1. Cuándo usar este skill

Actívalo cuando una entidad pública (o un particular obligado) reciba una o
varias peticiones, quejas, reclamos, solicitudes de información o consultas y
pida clasificarlas, priorizarlas, saber cuándo vencen o proyectar la respuesta.
También cuando pidan procesar la bandeja de peticiones del tablero en Google
Sheets (sección 10).

No lo uses para: memoriales dentro de un proceso judicial (si la petición se
refiere a un proceso en curso ante un juez, dilo: se tramita conforme a las
normas del proceso, no como derecho de petición), recursos contra actos
administrativos ni tutelas.

## 2. Regla de oro

**La respuesta debe resolver lo que se pidió.** De fondo, clara, precisa y
congruente con cada solicitud. Una respuesta que remite, aplaza o contesta otra
cosa no es respuesta. Si la entidad no tiene la información para resolver un
punto, se marca `[FALTA INSUMO DE LA DEPENDENCIA: <qué>]`; no se rellena.

## 3. Insumos mínimos

1. El texto de la petición y la fecha de radicación.
2. La información o el concepto de la dependencia que debe resolverla, si ya
   existe.

Si falta (1), pídelo y no continúes. Sin (2), clasifica y calcula el
vencimiento, pero el borrador queda con marcadores.

## 4. Procedimiento

**Paso 1. Clasifica cada petición** (Ley 1755 de 2015, art. 14):

| Tipo | Término legal |
|------|---------------|
| General (interés general o particular, quejas, reclamos) | 15 días hábiles |
| Documentos e información | 10 días hábiles |
| Consulta (concepto) | 30 días hábiles |

Si en un mismo escrito hay varios tipos, separa cada solicitud y aplica a cada
una su término.

Ojo con las peticiones de documentos e información: si no se responden en 10
días, se entienden aceptadas y la entidad ya no puede negar la entrega (art. 14,
num. 1). Ponlas primero en la fila de trabajo.

**Paso 2. Prioridad.** Marca como PRIORITARIA la petición que busca evitar un
perjuicio irremediable o proteger un derecho fundamental, o que viene de un
sujeto de especial protección. Explica por qué en una línea.

**Paso 3. Competencia.** Si la entidad no es la competente, la respuesta
proyectada es informar al peticionario y remitir la petición al competente
dentro de los cinco (5) días siguientes a la recepción (Ley 1755 de 2015, art.
21), con copia de la remisión. Con Croma, identifica la entidad competente y
sus datos de contacto (sección 10). Sin Croma, escribe
`[VERIFICAR: nombre exacto y canal de radicación de la entidad competente]`.

**Paso 4. Completitud.** Antes de tenerla por incompleta, revisa que lo que
falta sea de verdad necesario. La entidad no puede pedir requisitos o documentos
que no exija la ley, que no se necesiten para resolver o que ya estén en sus
archivos. Tampoco puede rechazar una petición por estar mal fundamentada (Ley
1755 de 2015, art. 16, parágrafos).

Si falta algo necesario, proyecta el requerimiento (art. 17):
- Se envía dentro de los 10 días siguientes a la radicación. Calcula esa fecha
  con el skill `calculo-de-terminos`.
- Dice qué falta y le da al peticionario hasta un mes para completarla. Puede
  pedir prórroga por un término igual.
- Advierte que, si no cumple, se entenderá que desistió. El desistimiento se
  decreta por acto motivado, que se notifica personalmente y solo admite
  reposición.

El plazo de un mes no lo calcula el programa: escribe
`[VERIFICAR TÉRMINO: un mes desde el requerimiento]`.

**Paso 5. Reserva.** Si se piden documentos que pueden tener reserva legal,
no los niegues por tu cuenta: marca `[DECISIÓN DE LA ENTIDAD: reserva, norma
que la establece]`. La negativa por reserva debe ser motivada y citar la norma
(Ley 1755 de 2015, arts. 24 y 25).

**Paso 6. Vencimiento.** Calcula el vencimiento de cada solicitud con el skill
`calculo-de-terminos` en modo `administrativo`, desde la fecha de radicación.
Si no se podrá responder a tiempo, proyecta el aviso al peticionario antes del
vencimiento, con los motivos y el plazo en que se responderá, que no puede
exceder del doble del término inicial (Ley 1755 de 2015, art. 14, parágrafo).

**Paso 7. Proyecta la respuesta** con la estructura de la sección 5.

## 5. Estructura de la respuesta

1. Ciudad y fecha `<<completar>>`, número de radicado de salida
   `<<completar>>`.
2. Destinatario y dirección de notificación tal como aparecen en la petición.
3. Asunto: "Respuesta a la petición radicada con el número ... del ...".
4. Una respuesta numerada por cada solicitud, en el mismo orden de la petición.
5. Recursos o acciones, si proceden según los criterios de la entidad.
6. Firma **en blanco**, con cargo del funcionario competente.

## 6. Criterios de la entidad

> Complete esta sección con la práctica de su entidad.

- Dependencias y temas de los que responde cada una: `<<completar>>`
- Modelos de respuesta que ya usa la entidad (pegarlos como recurso):
  `<<completar>>`
- Quién firma según el tipo de petición: `<<completar>>`
- Días de cierre propios de la entidad: `<<completar>>`
- Enlace del tablero en Google Sheets (pestaña `Peticiones`): `<<completar o dejar en blanco>>`
- Decisiones que siempre toma el jefe de la dependencia: `<<completar>>`

## 7. Reglas de estilo

- El peticionario no es abogado: lenguaje claro, sin jerga.
- Primero la respuesta, después la explicación.
- Sin fórmulas como "en atención a su amable comunicación" ni "nos permitimos".
- Cada respuesta numerada contesta exactamente lo que se pidió en ese punto.

## 8. Prohibiciones

1. No niegues información por reserva sin la decisión de la entidad y la norma.
2. No inventes datos, cifras ni actuaciones de la entidad.
3. No cites normas ni jurisprudencia que no te hayan aportado. Las
   excepciones son las normas de la Ley 1755 de 2015 que este skill usa para
   el trámite y las que consultes en Croma durante la conversación, con su
   enlace.
4. No calcules términos de cabeza.
5. No prometas fechas ni resultados que la entidad no haya decidido.
6. No completes la firma ni des la respuesta por enviada.
7. No marques `respuesta_enviada` en el tablero: eso lo hace la entidad.

## 9. Formato de salida

**Bloque 1. Ficha de trámite**

| Solicitud | Tipo | Término | Vence | Prioridad | Dependencia |
|-----------|------|---------|-------|-----------|-------------|

Si hay varias peticiones, este bloque va primero, ordenado por vencimiento.

**Bloque 2. Proyecto de respuesta**, con la estructura de la sección 5.

**Bloque 3. Para decisión del funcionario**: reservas, remisiones, insumos que
faltan y todos los marcadores abiertos. Al final, la nota de uso de IA:

"Respuesta proyectada con apoyo de IA generativa (`<<herramienta, modelo y
empresa>>`), skill respuesta-derecho-de-peticion, el `<<fecha>>`. Propósito:
clasificación y proyección de respuesta. Revisada por: `<<nombre y cargo>>`."

## 10. Con Google Sheets y Croma (opcional)

**Bandeja de peticiones en Google Sheets.** Úsala solo si hay un conector de
Google Sheets activo y la entidad indicó su hoja en la sección 6. Es la pestaña
`Peticiones` de la plantilla del tablero.

Columnas: `radicado`, `fecha_radicacion`, `peticionario`, `asunto`, `tipo`,
`dias`, `vence`, `alerta`, `alerta_al`, `prioridad`, `dependencia`,
`respuesta_enviada`, `verificar`, `observacion`, `clasificado_el`.

La entidad llena `radicado`, `fecha_radicacion`, `peticionario`, `asunto` y
`respuesta_enviada`. Tú llenas el resto, siempre en celdas vacías.

1. Lee la pestaña completa y ubica las columnas por su nombre. Las filas con
   `tipo` vacío están pendientes.
2. Clasifica cada pendiente (paso 1) y llena `tipo` y `dias`. Si solo tienes
   el `asunto` y no el texto de la petición, la clasificación es provisional:
   escribe "clasificación provisional: leer la petición" en `observacion`.
3. Llena `prioridad` con PRIORITARIA o NORMAL, según el paso 2. Llena
   `dependencia` solo si la sección 6 dice qué dependencia atiende ese tema.
4. Calcula todos los vencimientos con el programa del skill
   `calculo-de-terminos`, en lote y en modo administrativo:
   `python3 scripts/terminos.py --lote peticiones.csv --modo administrativo --hoy AAAA-MM-DD`.
   El programa reconoce `fecha_radicacion` y `dias`, y trata
   `respuesta_enviada` como cumplida.
5. Escribe `vence`, `alerta`, `alerta_al`, `verificar` y `clasificado_el`.
6. Responde con una tabla ordenada así: primero las prioritarias, luego por
   fecha de vencimiento. Marca las que ya vencieron.

Reglas de la hoja:
- No borres filas. No reescribas celdas con contenido, salvo `alerta` y
  `alerta_al`.
- No copies en la hoja el texto de la petición ni datos sensibles. En
  `asunto` van pocas palabras.
- Las filas cuyo radicado empieza por `EJEMPLO` no se procesan.

**Croma.** Si el conector está activo:

| Qué | Herramienta de Croma | Para qué |
|-----|----------------------|----------|
| Entidad competente | `sigep_entities_search` | Paso 3: nombre exacto, NIT y datos de contacto para remitir |
| Texto de una norma | `sidn_norms_search` | Citar el artículo exacto en la respuesta, con su enlace |

Cada dato de Croma lleva su fuente, fecha de corte (`as_of`) y enlace. Si
Croma falla, sigue sin él y deja los `[VERIFICAR: ...]`.
