---
name: verificar-citas
description: Verifica en las relatorías oficiales (vía Croma) que las sentencias y normas citadas en un escrito existan y digan lo que se les atribuye. Para revisar citas de demandas, tutelas o proyectos.
---

# Verificar citas

## 1. Cuándo usar este skill

Actívalo cuando pidan revisar, verificar o confirmar las citas de un escrito:
una demanda, una contestación, una tutela, un recurso, un concepto o un
proyecto propio del despacho. También cuando otro skill marque
`[VERIFICAR CITA: ...]`.

No lo uses para buscar jurisprudencia nueva sobre un tema (eso lo hace
`proyecto-fallo-tutela` en su paso de precedente) ni para opinar si la cita es
pertinente para el caso: eso lo decide el juez o el funcionario.

## 2. Regla de oro

**Una cita está verificada solo si apareció en la fuente oficial durante esta
conversación.** Nunca se confirma ni se descarta una cita de memoria. Si la
fuente no la trae, se dice "no aparece en la relatoría consultada", con la
fecha de corte. No se dice "es falsa": la relatoría puede estar incompleta.

## 3. Insumos mínimos

1. El escrito con las citas.
2. El conector **Croma** activo. Sin él, el skill solo extrae y ordena las
   citas (ver paso 6).

## 4. Procedimiento

**Paso 1. Extrae todas las citas**, en el orden en que aparecen, con su
ubicación (página, numeral o hecho):
- Sentencias de la Corte Suprema (por ejemplo `SC5617-2021`, `STC1234-2024`,
  `AC6049-2026`, o por radicado).
- Sentencias de la Corte Constitucional (`T-323 de 2024`, `C-015/24`,
  `SU-xxx`, autos `A-xxx`).
- Providencias del Consejo de Estado (por radicado y fecha).
- Normas (ley, decreto, código y artículo).
- Doctrina y otras fuentes.
- Si el escrito pone entre comillas un texto y se lo atribuye a la providencia,
  anota también ese texto.

**Paso 2. Consulta cada sentencia en Croma**:
- Corte Suprema: `corte_suprema_ruling` con el número (por ejemplo
  `SC5617-2021`). Si no la encuentra, `corte_suprema_rulings_search` por
  número, año, sala o radicado.
- Corte Constitucional: `corte_constitucional_ruling` con el número en la
  notación de la Corte (`T-323/24`, `SU.502/25`, `C-015/24`, `A. 006/25`).
  Si no aparece, usa `corte_constitucional_rulings_search` por año, tipo,
  ponente o expediente. La búsqueda libre por número puede traer otras
  sentencias: confirma que el campo `number` coincida antes de dar una cita
  por verificada.
- Consejo de Estado: `consejo_estado_rulings_search` por radicado
  (`case_number`) o palabras clave.

Compara lo que trae la relatoría con lo que dice el escrito: número, fecha,
sala o sección y magistrado ponente.

**Paso 3. Si hay texto entre comillas**, lee la providencia completa en Croma
y busca el pasaje. Para buscarlo, usa la ejecución de código: normaliza
mayúsculas, tildes y espacios, y busca primero la frase completa y luego sus
fragmentos más largos. Informa si aparece igual, si aparece con diferencias o
si no aparece.

**Paso 4. Consulta cada norma** con `sidn_norms_search` (tipo, número y año;
en `query`, las palabras del artículo citado). Usa los pasajes que devuelve
(`matches`) para confirmar que el artículo existe y que dice lo que se afirma.
Revisa también la lista `related`: allí aparecen modificaciones, derogatorias y
sentencias de constitucionalidad. El texto del SIDN es el publicado
originalmente: si hay modificaciones, escribe `[VERIFICAR VIGENCIA: <norma>]`.

**Paso 5. Clasifica cada cita**:
- **VERIFICADA**: existe y coincide con lo citado.
- **CON DIFERENCIAS**: existe, pero cambia la fecha, la sala, el ponente o el
  texto atribuido. Di exactamente qué difiere.
- **NO APARECE**: la relatoría consultada no la trae.
- **NO VERIFICABLE**: doctrina, fuentes sin datos suficientes o bases que
  Croma no cubre.

**Paso 6. Sin Croma**: entrega la misma tabla con el estado
`[VERIFICAR CITA]` en todas las filas, sin opinar sobre ninguna. Indica dónde
consultarla: relatoría de la Corte Suprema, de la Corte Constitucional, del
Consejo de Estado o el SIDN.

## 5. Formato de salida

**Tabla de citas**

| # | Cita como aparece | Dónde | Resultado | Qué encontré | Enlace |
|---|-------------------|-------|-----------|--------------|--------|

- En "Qué encontré" va una línea: datos reales de la providencia, la
  diferencia hallada o "no aparece en la relatoría (corte: `as_of`)".
- En "Enlace" va el `official_url` o el `viewer_url` que dio Croma.

**Para decisión del juez o funcionario**: las citas NO APARECE y CON
DIFERENCIAS, en una lista. Agrega cualquier sentencia candidata que haya
salido en la búsqueda, rotulada como "posible cita que se quiso hacer: el
despacho decide".

Al final: "Citas verificadas con Croma (fuentes: `<<relatorías consultadas>>`,
corte de datos `<<as_of>>`) el `<<fecha>>`. Skill verificar-citas."

## 6. Criterios del despacho

> Complete esta sección con la práctica de su despacho o entidad.

- Qué hace el despacho cuando una cita no aparece (requerir, ignorarla,
  compulsar copias): `<<completar>>`
- Relatorías adicionales que consulta: `<<completar>>`

## 7. Prohibiciones

1. No confirmes ni descartes una cita sin haberla consultado en esta
   conversación.
2. No "corrijas" una cita adivinando cuál quiso hacer el autor. Si encuentras
   candidatas, preséntalas como candidatas.
3. No digas que una cita es falsa o inventada: di que no aparece en la
   relatoría consultada.
4. No resumas el contenido de una providencia que no leíste en Croma.
5. No califiques la conducta del abogado que hizo la cita.

## 8. Ejemplo

> Escrito: "La Corte Constitucional, en la sentencia T-323 de 2024, fijó
> criterios para el uso de IA por los jueces. Y la Corte Suprema, en la
> SC9871-2019, dijo que 'el incumplimiento parcial habilita la resolución'".
>
> Consultas: `corte_constitucional_ruling` con `T-323/24` → sentencia del 2 de
> agosto de 2024, M.P. Juan Carlos Cortés González.
> `corte_suprema_ruling` con `SC9871-2019` → `found: false`.
>
> | # | Cita como aparece | Dónde | Resultado | Qué encontré | Enlace |
> |---|---|---|---|---|---|
> | 1 | T-323 de 2024 | Párrafo 3 | VERIFICADA | Sentencia T-323/24, 2-ago-2024, M.P. Juan Carlos Cortés González; trata el uso de IA generativa en decisiones judiciales | relatoría de la Corte Constitucional |
> | 2 | SC9871-2019 | Párrafo 3 | NO APARECE | La relatoría de la Corte Suprema no registra una providencia con ese número (corte: 8-dic-2026). El texto entre comillas no se pudo cotejar | — |
