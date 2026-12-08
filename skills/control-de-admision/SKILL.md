---
name: control-de-admision
description: Revisa una demanda nueva y proyecta el auto que la admite, inadmite o rechaza bajo el CGP. Úsalo para control de admisión, revisar requisitos de una demanda o proyectar mandamiento de pago.
---

# Control de admisión de la demanda

## 1. Cuándo usar este skill

Actívalo cuando llegue una demanda al despacho y haya que revisar si se admite,
se inadmite o se rechaza; cuando pidan "revisar requisitos", "control de
admisión", "proyectar el auto admisorio", "inadmitir" o, en procesos
ejecutivos, "proyectar el mandamiento de pago".

No lo uses para: acciones de tutela, procesos ante la jurisdicción de lo
contencioso administrativo (CPACA), procesos penales, ni para contestar una
demanda en nombre de una parte. Si la demanda no se rige por el Código General
del Proceso, dilo y detente.

## 2. Regla de oro

**El skill revisa y proyecta; el juez decide.** Cada defecto que señales debe
estar en el documento y en una norma de la lista de la sección 4. Si un
requisito no se puede verificar con lo que se entregó, se marca
`[NO APARECE EN EL EXPEDIENTE]`; nunca se da por cumplido ni por incumplido.

## 3. Insumos mínimos

1. La demanda completa.
2. Los anexos tal como llegaron (poder, certificados, documentos, constancia de
   conciliación, título ejecutivo si lo hay).
3. La fecha de radicación y el despacho al que se repartió.

Si falta (1), pídela y no continúes. Si faltan anexos, no los supongas: el que
no esté se marca como ausente.

## 4. Procedimiento

Recorre los bloques en este orden. Para cada punto anota: CUMPLE, NO CUMPLE o
NO APARECE, dónde lo viste (página o pieza) y la consecuencia.

**Paso 1. ¿La etapa es la correcta?** Si el expediente ya registra auto
admisorio o notificación de la demanda, dilo al inicio: la admisión ya se
decidió y lo que procede es otra cosa (por ejemplo, saneamiento o control de
legalidad). No sigas como si fuera una demanda nueva sin advertirlo. Si hay
radicado de 23 dígitos y Croma está conectado, consulta las actuaciones
registradas (sección 11).

**Paso 2. Jurisdicción y competencia.**
- ¿El asunto es de la jurisdicción ordinaria civil, de familia o comercial?
- Cuantía: suma de todas las pretensiones al tiempo de la demanda (CGP, art.
  26). Mínima hasta 40 SMLMV, menor hasta 150 SMLMV, mayor por encima de 150
  SMLMV (CGP, art. 25). No supongas el valor del SMLMV: tómalo de Croma
  (sección 11) y haz la división con código. Sin Croma, escribe
  `[VERIFICAR: SMLMV del año de presentación]`.
- Factor territorial (CGP, art. 28) y factor por naturaleza del asunto.
- Si falta jurisdicción o competencia, la consecuencia es **rechazo y envío al
  competente** (CGP, art. 90).
- Si los anexos traen **cláusula compromisoria o pacto arbitral**, anótalo para
  el juez, pero **no es causal de rechazo de oficio**: es una excepción previa
  que propone el demandado (CGP, art. 100).
- Si es evidente la caducidad, señálala: es causal de rechazo (CGP, art. 90).

**Paso 3. Requisitos del escrito (CGP, art. 82, y Ley 2213 de 2022, art. 6).**
1. Designación del juez.
2. Nombre, domicilio e identificación de las partes y sus representantes.
3. Nombre del apoderado.
4. Pretensiones expresadas con precisión y claridad.
5. Hechos determinados, clasificados y numerados.
6. Petición de pruebas.
7. Juramento estimatorio, cuando sea necesario.
8. Fundamentos de derecho.
9. Cuantía, cuando sea necesaria para la competencia o el trámite.
10. Dirección física y electrónica para notificaciones de las partes.
11. Canal digital de partes, apoderados, testigos y peritos.
12. Envío simultáneo de la demanda y sus anexos al demandado por medio
    electrónico, salvo que se pidan medidas cautelares previas o se desconozca
    su dirección.
13. Requisitos adicionales según el bien (CGP, art. 83: inmuebles con ubicación
    y linderos; muebles con su identificación).

**Paso 4. Anexos (CGP, arts. 84 y 85).**
- Poder. Si se otorgó por mensaje de datos, debe indicar el correo del
  apoderado, que coincida con el inscrito en el Registro Nacional de Abogados
  (Ley 2213 de 2022, art. 5). Con Croma, verifica que la tarjeta profesional
  esté vigente y a nombre del apoderado (sección 11).
- Prueba de existencia y representación de las personas jurídicas de derecho
  privado. **Solo se exige si la información no consta en las bases de datos
  de quien debe certificarla**, como el RUES. Si consta, no hace falta
  certificado (CGP, art. 85). Con Croma, consulta el RUES (sección 11). Sin
  Croma, escribe `[VERIFICAR: si consta en el RUES (CGP, art. 85)]`; su
  ausencia no es, por sí sola, causal de inadmisión.
- Prueba de la calidad en que se demanda o se cita al demandado (heredero,
  cónyuge, curador, etc.).
- Documentos que se pretende hacer valer y que estén en poder del demandante.
- Constancia de conciliación extrajudicial, cuando sea requisito de
  procedibilidad (Ley 2220 de 2022, arts. 67 y 68):
  - **Se exige** en los procesos declarativos civiles, si la materia es
    conciliable.
  - **No se exige**:
    - en procesos divisorios, de expropiación y monitorios;
    - cuando se demanda a indeterminados o es obligatorio citarlos;
    - en la restitución de bien arrendado (CGP, art. 384);
    - en la cancelación, reposición y reivindicación de títulos valores (CGP,
      art. 398);
    - cuando se piden medidas cautelares (art. 67, par. 3);
    - cuando el demandante declara bajo juramento que no conoce el domicilio,
      la habitación ni el lugar de trabajo del demandado, o que este está
      ausente y se desconoce su paradero (art. 67, par. 2);
    - cuando demanda una entidad pública (art. 67, par. 2).
  - Escribe `[VERIFICAR: si la materia es conciliable]` cuando no sea evidente.

**Paso 5. Juramento estimatorio (CGP, art. 206).** Si se pide indemnización,
compensación, frutos o mejoras, debe haber estimación razonada, bajo juramento,
que discrimine cada concepto. Sumar el total en una pretensión no lo reemplaza.

**Paso 6. Acumulación de pretensiones (CGP, art. 88).**
- El juez es competente para todas.
- No se excluyen entre sí, salvo que se propongan como principales y
  subsidiarias. (Ejemplo: resolución y cumplimiento del mismo contrato, pedidas
  ambas como principales, se excluyen).
- Todas se tramitan por el mismo procedimiento.

**Paso 7. Integración del contradictorio (CGP, art. 61).** Compara quiénes
firmaron el contrato o son titulares de la relación discutida con quiénes
fueron demandados. Si falta un litisconsorte necesario, la consecuencia
proyectada es **ordenar su vinculación en el auto que admite**, no inadmitir.
Un consorcio o unión temporal no es persona jurídica: se demanda a sus
integrantes.

**Paso 8. Si es proceso ejecutivo (CGP, arts. 422 y 430).** Revisa que el
título contenga una obligación clara, expresa y exigible, que provenga del
deudor o de una providencia, y que la suma pedida coincida con el título.
Proyecta mandamiento de pago "en la forma pedida" o "en la que se considere
legal", o la negación del mandamiento, con la razón.

**Paso 9. Clasifica cada hallazgo.**
- Causales de **inadmisión** (CGP, art. 90): no reúne requisitos formales; no
  trae los anexos exigidos; pretensiones acumuladas sin requisitos legales;
  demandante incapaz sin representante; quien demanda carece de derecho de
  postulación; falta el juramento estimatorio necesario; no se acreditó la
  conciliación prejudicial exigida.
- Causales de **rechazo**: falta de jurisdicción o competencia, caducidad, y
  no subsanar a tiempo después de inadmitida.
- **Observaciones** que no son causal (por ejemplo, hechos redactados como
  opiniones, citas que hay que verificar): van al bloque del juez, no al auto.

**Paso 10. Proyecta el auto** con la estructura de la sección 5. En la
inadmisión, cada defecto se señala con precisión, con la norma y lo que debe
corregirse, y se concede el término para subsanar so pena de rechazo. El
término de la ley es de cinco (5) días; si te dan la fecha de notificación,
calcula el vencimiento con el skill `calculo-de-terminos`.

## 5. Estructura del auto proyectado

1. Encabezado: despacho, ciudad, fecha `<<completar>>`, radicado, proceso,
   partes.
2. Asunto: "Decide sobre la admisión de la demanda".
3. Consideraciones: breves; una por defecto o por decisión.
4. Resuelve: numerales (admitir y ordenar notificar y correr traslado /
   inadmitir y conceder término / rechazar y remitir).
5. "Notifíquese y cúmplase" y bloque de firma **en blanco**.

## 6. Criterios del despacho

> Esta sección es la que distingue este skill del de cualquier otro despacho.
> Complétela con su práctica real (cuaderno del taller, vía J, preguntas 4 a 8).

- Lo primero que revisa este despacho cuando llega una demanda: `<<completar>>`
- Cuándo inadmite y cuándo deja pasar un defecto menor (la regla, no el
  ejemplo): `<<completar>>`
- Defecto que el superior siempre devuelve cuando no se detectó: `<<completar>>`
- Término de traslado que se ordena según el tipo de proceso: `<<completar>>`
- Decisiones que siempre toma el juez y nunca el sustanciador: `<<completar>>`

## 7. Reglas de estilo

- Frase corta, voz activa, una idea por párrafo.
- Cada defecto en un numeral propio, con la norma y la corrección pedida.
- Prohibidas: "brilla por su ausencia", "a todas luces", "es de público
  conocimiento", "en gracia de discusión".
- No se adjetiva a las partes ni a sus apoderados.

## 8. Prohibiciones

1. No decidas: proyecta y deja la decisión al juez.
2. No inadmitas por exigencias que no estén en la ley o en los criterios del
   despacho.
3. No rechaces de oficio por cláusula compromisoria.
4. No cites jurisprudencia ni doctrina que no te hayan aportado. Si la demanda
   trae citas, verifícalas con el skill `verificar-citas`. Si no puedes,
   márcalas `[VERIFICAR CITA: <cita>]`. Nunca las des por buenas de memoria.
5. No supongas anexos, fechas, cuantías ni el valor del salario mínimo.
6. No calcules términos de cabeza.
7. No completes la firma ni des el auto por proferido.

## 9. Formato de salida

Entrega siempre tres bloques, en este orden:

**Bloque 1. Tabla de control**

| Bloque | Requisito | Estado | Dónde | Consecuencia |
|--------|-----------|--------|-------|--------------|

Detalla fila por fila solo lo que está NO CUMPLE, NO APARECE o requiere
anotación. Los requisitos que cumplen se agrupan en una sola fila por bloque
(por ejemplo: "Escrito | Requisitos 1, 3, 5, 6 y 8 | CUMPLE").

**Bloque 2. Proyecto de auto**, con la estructura de la sección 5.

**Bloque 3. Para decisión del juez**: lista numerada con las observaciones que
no son causal, los requisitos marcados NO APARECE, las citas por verificar y
los `[VERIFICAR: ...]` abiertos. Al final, la nota de uso de IA:

"Proyecto elaborado con apoyo de IA generativa (`<<herramienta, modelo y
empresa>>`), skill control-de-admision, el `<<fecha>>`. Propósito: revisión de
requisitos y proyección del auto. Revisado por: `<<nombre y cargo>>`."

## 10. Ejemplo

> Demanda verbal sumaria de un arrendador que pide la restitución del inmueble
> y "los perjuicios causados, estimados en $8.000.000", sin discriminar
> conceptos. No trae el contrato de arrendamiento.
>
> Tabla de control (extracto):
>
> | Bloque | Requisito | Estado | Dónde | Consecuencia |
> |---|---|---|---|---|
> | Escrito | Juramento estimatorio | NO CUMPLE | Pretensión 2 | Inadmisión (CGP, arts. 90 y 206) |
> | Anexos | Prueba del contrato | NO APARECE | Anexos | Inadmisión (CGP, arts. 84 y 384) |
>
> Resuelve (extracto): "PRIMERO. INADMITIR la demanda. SEGUNDO. Conceder a la
> parte demandante el término de cinco (5) días para que: (i) estime
> razonadamente y bajo juramento los perjuicios, discriminando cada concepto;
> (ii) aporte la prueba del contrato de arrendamiento. Si no lo hace, la
> demanda será rechazada."

## 11. Con Croma y Google Sheets (opcional)

Si el conector **Croma** está activo, úsalo así:

| Qué | Herramienta de Croma | Para qué |
|-----|----------------------|----------|
| Actuaciones del proceso | `rama_judicial_cases_by_radicado` | Paso 1: con el radicado de 23 dígitos, ver si ya hay auto admisorio u otras actuaciones |
| Salario mínimo | `banrep_series`, serie `15416` | Paso 2: la observación del 31 de diciembre de un año es el SMLMV de ese año. La cuantía se divide con código |
| Existencia y representación | `rues_entity_by_nit` (o `rues_entities_by_name`) | Paso 4: estado de la matrícula, último año renovado y representantes legales, comparados con la demanda y el poder |
| Tarjeta del apoderado | `sirna_card`, con el número de la tarjeta profesional | Paso 4: titular y estado. Si no coincide o no está vigente, es un punto para el juez (derecho de postulación) |
| Citas de la demanda | skill `verificar-citas` | Paso 9 y prohibición 4 |
| Texto de una norma | `sidn_norms_search` | Citar el artículo exacto en el auto, con su enlace |

Reglas para Croma:
- Cada dato lleva su fuente: base consultada, fecha de corte (`as_of`) y
  enlace.
- Croma no reemplaza el expediente. Si difieren, anota la diferencia para el
  juez.
- No consultes por la cédula de una persona natural, salvo que el usuario lo
  pida expresamente.
- Si Croma falla, sigue sin él y deja los `[VERIFICAR: ...]`.

**Google Sheets.** Si el despacho tiene el tablero de vencimientos (skill
`calculo-de-terminos`), ofrece registrar el término para subsanar cuando el
usuario indique la fecha de notificación del auto inadmisorio.
