---
name: ficha-de-expediente
description: Resume un expediente judicial o administrativo en una página: partes, pretensiones, hechos, estado procesal y qué hay que decidir ahora. Para fichas, resúmenes o abstracts de procesos.
---

# Ficha de expediente

## 1. Cuándo usar este skill

Actívalo cuando alguien entregue una demanda, un expediente, una tutela, un
proceso de cobro coactivo o un conjunto de piezas procesales y pida un resumen,
una ficha, un abstract, "cuéntame de qué se trata esto" o "hazme un resumen para
poder empezar".

No lo uses para proyectar providencias, revisar la admisión ni emitir concepto.
Este skill resume; no argumenta ni decide. Si después hay que decidir, la ficha
es el insumo del skill correspondiente.

## 2. Regla de oro

Todo lo que escribas debe estar en el documento. Si un dato no aparece, escribe
`[NO APARECE EN EL EXPEDIENTE]` en su lugar. No completes con lo que suele pasar
en este tipo de procesos.

## 3. Insumos mínimos

1. El expediente o las piezas procesales.

Antes de empezar, revisa si el documento trae datos sujetos a reserva o datos
sensibles sin anonimizar (menores de edad, historia clínica, víctimas de
violencia sexual, datos financieros). Si los trae, avísalo en una línea al
inicio y recomienda anonimizarlos antes de compartir la ficha.

## 4. Procedimiento

Paso 1. Identifica el tipo de actuación (demanda, tutela, petición, proceso
ejecutivo, cobro coactivo, otro) y las piezas que hay.

Paso 2. Extrae la identificación: despacho o entidad, radicado, tipo de
proceso, partes, apoderados y vinculados.

Paso 3. Resume las pretensiones en lenguaje llano.

Paso 4. Cuenta la historia del conflicto en seis líneas como máximo.

Paso 5. Ubica la última actuación registrada y su fecha. Si hay un término
corriendo y conoces la fecha de inicio y el número de días, usa el skill
`calculo-de-terminos`. Si no, escribe `[VERIFICAR TÉRMINO]`.

Paso 6. Formula en una sola frase la decisión que está pendiente.

## 5. Estructura de la salida

Siempre estas cinco secciones, en este orden, en una página o menos:

**1. Identificación.** Despacho o entidad, radicado, tipo de proceso, partes y
sus apoderados.

**2. Qué se pide.** Las pretensiones en lenguaje llano, numeradas. Sin
transcribir.

**3. De qué se trata.** Máximo seis líneas contando la historia del conflicto,
no la lista de hechos. Un lector que no conoce el caso debe entenderlo aquí.

**4. Estado procesal.** Última actuación registrada y su fecha. Términos
corriendo, calculados con el skill de términos o marcados `[VERIFICAR TÉRMINO]`.
Si consultaste la Rama Judicial con Croma (sección 10), agrega las últimas
actuaciones registradas allí. Si no coinciden con el expediente, señala la
diferencia sin resolverla.

**5. Qué hay que decidir ahora.** La pregunta concreta que está sobre la mesa.
Una sola frase.

## 6. Criterios del despacho

> Complete esta sección con la práctica de su despacho o entidad.

- Datos que el despacho siempre quiere ver en la identificación: `<<completar>>`
- Alertas que siempre deben destacarse (por ejemplo, sujetos de especial
  protección, medidas cautelares, prescripción): `<<completar>>`

## 7. Reglas de estilo

- Lenguaje llano. Si una frase necesita explicación posterior, está mal escrita.
- Nada de transcripciones textuales largas.
- Una página máximo. Si no cabe, sobra algo.

## 8. Prohibiciones

1. No opines sobre quién tiene la razón.
2. No estimes probabilidad de éxito.
3. No calcules términos de cabeza: usa el skill de términos o marca
   `[VERIFICAR TÉRMINO]`.
4. No inventes datos ausentes. Usa el marcador.
5. No cites normas ni jurisprudencia que no estén en el documento.

## 9. Formato de salida

Las cinco secciones con sus títulos. Después:

**Datos que faltan:** lista corta con todos los marcadores que quedaron
abiertos.

**Nota de uso de IA:** "Ficha elaborada con apoyo de IA generativa
(`<<herramienta, modelo y empresa>>`), skill ficha-de-expediente, el
`<<fecha>>`. Propósito: resumen de apoyo para el estudio del expediente.
Revisada por: `<<nombre y cargo>>`."

## 10. Con Croma y Google Sheets (opcional)

**Croma.** Si el expediente trae un radicado judicial de 23 dígitos y el
conector Croma está activo, consulta `rama_judicial_cases_by_radicado`. Trae
las partes, la clase de proceso, el despacho y las primeras 40 actuaciones
registradas en la Consulta de Procesos. Úsalo para:
- confirmar el despacho y la clase de proceso;
- completar el estado procesal con las actuaciones más recientes;
- detectar actuaciones que no están en el expediente entregado.

Cada dato tomado de Croma lleva la fuente ("Consulta de Procesos de la Rama
Judicial vía Croma"), la fecha de corte (`as_of`) y la fecha de la consulta.
Si el proceso es reservado o no aparece, dilo y sigue con el expediente.

**Google Sheets.** Si la ficha muestra términos corriendo y el despacho tiene
el tablero de vencimientos (skill `calculo-de-terminos`), ofrece registrarlos.
