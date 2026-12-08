---
name: calculo-de-terminos
description: Calcula términos en días hábiles con festivos y vacancia judicial de Colombia y lleva el tablero de vencimientos en Google Sheets. Para saber cuándo vence algo o qué vence esta semana.
---

# Cálculo de términos

## 1. Cuándo usar este skill

Actívalo cuando alguien pregunte cuándo vence un término, hasta qué día hay
para contestar, subsanar, impugnar, fallar o responder, o cuando otro skill
necesite una fecha de vencimiento. También cuando pidan registrar un término
en el tablero del despacho, o pregunten "¿qué vence esta semana?" o "¿qué
está vencido?".

No lo uses para términos en meses o años (por ejemplo, desistimiento tácito o
caducidad): esta versión solo cuenta días hábiles. Para esos escribe
`[VERIFICAR TÉRMINO: <cuál>]` y explica que debe calcularse a mano.

## 2. Regla de oro

**Ningún término se calcula de cabeza.** Siempre se ejecuta el programa
`scripts/terminos.py` de la carpeta de este skill. Si no puedes ejecutar
código, dilo, escribe `[VERIFICAR TÉRMINO]` y no des ninguna fecha.

## 3. Insumos mínimos

1. La fecha de la notificación, del envío del mensaje de datos o de la
   radicación.
2. El número de días hábiles del término.
3. Si es un término judicial o administrativo.

Si falta (1) o (2), pídelo y no continúes. No supongas el número de días de un
término: si el usuario no lo dice y no está en el documento, pregúntalo.

## 4. Procedimiento

Paso 1. Identifica el tipo de notificación:
- Personal en el despacho o por estado: la fecha es el día de la notificación.
- Personal por mensaje de datos (correo electrónico): usa `--envio-electronico`
  con la fecha del envío.
- Radicación de una petición ante una entidad: la fecha es la de radicación.

Paso 2. Elige el modo:
- `judicial` (por defecto): salta fines de semana, festivos, vacancia judicial
  colectiva del 20 de diciembre al 10 de enero y lunes a miércoles santos.
- `administrativo`: salta solo fines de semana y festivos. Úsalo para derechos
  de petición y trámites ante entidades.
- Si el despacho no tiene vacancia colectiva, agrega `--sin-vacancia`.

Paso 3. Si el usuario conoce días de suspensión de términos (cierres,
acuerdos del CSJ, paros), agrégalos con `--suspension AAAA-MM-DD:AAAA-MM-DD`.

Paso 4. Ejecuta:

```
python3 scripts/terminos.py --desde AAAA-MM-DD --dias N [--modo administrativo] [--envio-electronico] [--suspension AAAA-MM-DD:AAAA-MM-DD]
```

Para revisar los festivos de un año: `python3 scripts/terminos.py --festivos AAAA`.

Paso 5. Copia en tu respuesta la fecha de vencimiento, los días contados y
**todas** las líneas `[VERIFICAR: ...]` que imprime el programa.

Paso 6. Si el despacho tiene tablero en Google Sheets (sección 7), ofrece
registrar el término y hazlo solo si el usuario acepta o si los criterios dicen
registrar siempre (ver sección 6).

**Varios términos a la vez.** Pásalos al programa en un CSV con encabezados
`radicado,actuacion,desde,dias,modo,envio_electronico,cumplido` y ejecuta:

```
python3 scripts/terminos.py --lote archivo.csv --hoy AAAA-MM-DD
```

El programa devuelve cada fila con `vence`, `habiles_restantes`, `alerta`
(VENCIDO, VENCE HOY, VENCE EN N DÍAS HÁBILES, CUMPLIDO o ERROR), `verificar`
y `observacion`. Una fila con error no detiene las demás; repórtala.

## 5. Formato de salida

1. **Vence:** día de la semana, fecha completa.
2. **Cómo se contó:** fecha inicial, cuándo empezó a correr, modo usado y días
   inhábiles saltados.
3. **Para verificar:** las líneas `[VERIFICAR: ...]` del programa, sin quitar
   ninguna.

## 6. Tablero de vencimientos (Google Sheets)

Úsalo solo si hay un conector de Google Sheets activo y el despacho indicó su
hoja en la sección 7. La plantilla tiene dos pestañas: `Terminos` y
`Peticiones` (esta la usa `respuesta-derecho-de-peticion`).

Columnas de `Terminos`: `radicado`, `actuacion`, `desde`, `dias`, `modo`,
`envio_electronico`, `vence`, `alerta`, `alerta_al`, `cumplido`,
`responsable`, `verificar`, `observacion`, `registrado_el`.

**Registrar un término.** Lee primero la fila de encabezados y ubica las
columnas por nombre, no por posición. Agrega una fila nueva al final con lo
calculado por el programa. Fechas en formato AAAA-MM-DD. En `verificar` van
las verificaciones cortas del programa. `cumplido` y `responsable` los llena
el despacho.

**"¿Qué vence esta semana?"**
1. Lee la pestaña completa.
2. Pásala al programa con `--lote` y `--hoy` igual a la fecha de hoy.
3. Responde con una lista ordenada por vencimiento: primero lo VENCIDO, luego
   lo que vence hoy y luego lo que vence en los próximos cinco días hábiles.
   Cada línea lleva radicado, actuación, fecha y responsable.
4. Si el usuario lo pide, actualiza solo las columnas `alerta` y `alerta_al`
   de esas filas. Si el programa reporta una diferencia con el `vence` de la
   hoja, no la corrijas: anótala en `observacion` y avísale al usuario.

**Reglas de la hoja**
- Solo agregas filas o llenas celdas vacías. No borras filas ni reescribes
  celdas con contenido, salvo `alerta` y `alerta_al`.
- No escribes nombres de las partes: basta el radicado y la actuación.
- Si la hoja no tiene los encabezados de la plantilla, no escribas: explica qué
  falta.
- Las filas cuyo radicado empieza por `EJEMPLO` no se cuentan.

## 7. Criterios del despacho

> Complete esta sección con la práctica de su despacho o entidad.

- Días de cierre propios del despacho o la entidad que deben agregarse como
  suspensión: `<<completar>>`
- ¿El despacho tiene vacancia judicial colectiva? `<<completar: sí / no>>`
- Términos que el despacho cuenta en días calendario y no hábiles: `<<completar>>`
- Enlace del tablero en Google Sheets: `<<completar o dejar en blanco>>`
- ¿Registrar siempre en el tablero sin preguntar? `<<completar: sí / no>>`

## 8. Prohibiciones

1. No calcules ni corrijas a mano la fecha que da el programa.
2. No omitas las líneas `[VERIFICAR: ...]`.
3. No afirmes cuántos días tiene un término si no está en el documento o no te
   lo dijo el usuario.
4. No digas que un término "ya venció" sin haber ejecutado el programa con la
   fecha correcta.
5. No borres ni reescribas filas del tablero.

## 9. Ejemplo

> Usuario: "Notificaron personalmente el auto admisorio de un verbal el 19 de
> agosto de 2026. ¿Hasta cuándo hay para contestar? El traslado es de 20 días."
>
> Ejecutar: `python3 scripts/terminos.py --desde 2026-08-19 --dias 20`
>
> Respuesta: **Vence el miércoles 16 de septiembre de 2026.** Empezó a correr el
> 20 de agosto; se saltaron fines de semana. Para verificar: suspensiones de
> términos en el periodo, si el expediente estuvo al despacho y la hora de
> cierre del despacho.
