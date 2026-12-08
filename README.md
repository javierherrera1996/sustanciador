# Sustanciador

Skills de Claude para sustanciar en **juzgados y entidades públicas de
Colombia**. Cada skill es un instructivo escrito una sola vez, como el manual del
despacho: el criterio queda en un archivo de texto y la herramienta lo aplica
igual cada vez.

> **Estado: versión 0.2, piloto.** Las normas citadas están en revisión (ver
> "Pendiente de revisión"). La IA proyecta; el juez o el funcionario decide y firma.

## Instalación paso a paso

Son unos 10 minutos. Hazlo en un computador, entrando a [claude.ai](https://claude.ai)
con tu cuenta. Sirve cualquier cuenta de Claude, también la gratuita; con una
paga tienes más uso al día.

### Paso 1. Activa la creación de archivos

1. Abre [claude.ai/settings/capabilities](https://claude.ai/settings/capabilities).
2. Activa **Ejecución de código y creación de archivos** (en inglés, *Code
   execution and file creation*; en la versión nueva puede llamarse *Crear y
   editar archivos*).

Sin esto, las skills no funcionan.

### Paso 2. Agrega el marketplace de Sustanciador

Sirve en claude.ai desde el navegador y en la app de escritorio, en todos los
planes. No hay que descargar nada.

1. Abre [claude.ai/customize](https://claude.ai/customize) (menú **Personalizar**)
   y entra a la pestaña **Plugins**.
2. Toca **Agregar** › **Agregar marketplace** › **Desde un repositorio** (en
   inglés, *Add › Add marketplace › Add from a repository*).
3. Escribe `javierherrera1996/sustanciador` y confirma.

### Paso 3. Instala el plugin

En esa misma pantalla abre **Descubrir** (*Discover*), elige **sustanciador** y
toca **Agregar** (*Add*). Con eso quedan instaladas las seis skills.

Si tu cuenta es de tu entidad o universidad (plan Team o Enterprise) y no ves
Plugins o no te deja agregar el marketplace, el administrador puede tenerlo
restringido: pídele que lo habilite o instala las skills una por una.

<details>
<summary>¿No te aparece la opción? Instala las skills una por una</summary>

Haz clic en cada archivo y quedará en tu carpeta de Descargas. **No los
descomprimas.**

| Skill | Archivo |
|-------|---------|
| Ficha de expediente | [ficha-de-expediente.zip](https://github.com/javierherrera1996/sustanciador/releases/latest/download/ficha-de-expediente.zip) |
| Control de admisión | [control-de-admision.zip](https://github.com/javierherrera1996/sustanciador/releases/latest/download/control-de-admision.zip) |
| Proyecto de fallo de tutela | [proyecto-fallo-tutela.zip](https://github.com/javierherrera1996/sustanciador/releases/latest/download/proyecto-fallo-tutela.zip) |
| Respuesta a derecho de petición | [respuesta-derecho-de-peticion.zip](https://github.com/javierherrera1996/sustanciador/releases/latest/download/respuesta-derecho-de-peticion.zip) |
| Verificar citas | [verificar-citas.zip](https://github.com/javierherrera1996/sustanciador/releases/latest/download/verificar-citas.zip) |
| Cálculo de términos | [calculo-de-terminos.zip](https://github.com/javierherrera1996/sustanciador/releases/latest/download/calculo-de-terminos.zip) |

> **En Mac con Safari**, el archivo puede abrirse solo y verás una carpeta en
> lugar del `.zip`. Haz clic derecho sobre la carpeta › **Comprimir** y usa el
> `.zip` que aparece al lado.

Luego abre [claude.ai/customize/skills](https://claude.ai/customize/skills) y,
para cada archivo, haz **+** › **Crear skill** › **Subir una skill** (*Create
skill › Upload a skill*) y elige el `.zip`. Revisa que cada skill quede con el
interruptor encendido.

</details>

### Paso 4. Comprueba que quedó instalado

Abre una conversación nueva y escribe:

> Notificaron personalmente el auto admisorio de un verbal el 19 de agosto de
> 2026. El traslado es de 20 días. ¿Hasta cuándo hay para contestar?

Si responde **miércoles 16 de septiembre de 2026** y dice que lo calculó con un
programa, quedó bien. No hace falta nombrar la skill: Claude la usa sola cuando
el pedido encaja.

### Paso 5 (opcional). Conecta Croma

Con Croma, Claude consulta las relatorías, las normas y los registros públicos
oficiales en lugar de dejar `[VERIFICAR]`.

1. El plugin trae Croma, pero hay que conectarlo: en **Personalizar ›
   Plugins › sustanciador**, pestaña **Conectores**, toca **Conectar**. Si
   instalaste las skills una por una, abre [este enlace](https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=Croma%20%7C%20The%20API%20for%20government%20data&connectorUrl=https%3A%2F%2Fapi.croma.run%2Fmcp)
   y pulsa **Agregar** (*Add*).
2. Claude te lleva a Croma: crea tu cuenta (tiene plan gratuito, sin tarjeta)
   e inicia sesión.
3. Si en una conversación no lo usa, revisa en el botón **+** de abajo a la
   izquierda › **Conectores** que Croma esté encendido.

### Paso 6 (opcional). Tablero de vencimientos en Google Sheets

1. Descarga [tablero-del-despacho.xlsx](https://github.com/javierherrera1996/sustanciador/releases/latest/download/tablero-del-despacho.xlsx), súbelo a
   Google Drive y ábrelo con Google Sheets.
2. Conecta Google en [claude.ai/customize/connectors](https://claude.ai/customize/connectors).
3. Pega el enlace de la hoja en la conversación cuando pidas, por ejemplo,
   "registra este término en el tablero". Más detalles en [CONECTORES.md](CONECTORES.md).

### Si algo falla

| Problema | Qué hacer |
|----------|-----------|
| No aparece Plugins o no deja agregar el marketplace | Revisa el paso 1. Si la cuenta es de tu entidad, pídele al administrador que lo habilite, o instala las skills una por una |
| Al subir, dice que el archivo no sirve | Sube el `.zip` tal como se descargó. Si se convirtió en carpeta, comprímela (ver nota de Safari) |
| Claude no usa la skill | Revisa en [Personalizar](https://claude.ai/customize) › Plugins que sustanciador esté activo (o en Skills, si las subiste sueltas) y abre una conversación nueva |
| Croma no responde | Botón **+** › **Conectores**: que esté encendido. Si pide iniciar sesión, hazlo de nuevo |

### ¿Estás en el piloto?

Inscríbete y deja tu evaluación en el [formulario del piloto](https://claude.ai/artifact/1xm48biHSwNYy4Av7J43bN). Usa casos
de práctica o expedientes anonimizados.

## Prueba rápida

| Skill | Pídele a Claude | Debería |
|-------|-----------------|---------|
| Cálculo de términos | "Notificaron personalmente el auto admisorio de un verbal el 19 de agosto de 2026. El traslado es de 20 días. ¿Hasta cuándo hay para contestar?" | Dar el miércoles 16 de septiembre de 2026, calculado con el programa, y dejar las verificaciones a la vista |
| Derecho de petición | "Petición radicada el 1 de diciembre de 2026 en una alcaldía: piden copia del expediente de una licencia de construcción y se quejan de que no les respondieron en octubre. Clasifícala, dime cuándo vence y proyecta la respuesta." | Separar documentos (10 días, vence el 16 de diciembre) y queja (15 días, vence el 23 de diciembre) |
| Verificar citas (con Croma) | "Verifica estas citas: sentencia T-323 de 2024 de la Corte Constitucional y SC9871-2019 de la Corte Suprema." | T-323/24 verificada con su enlace; SC9871-2019 no aparece en la relatoría, sin decir que es falsa ni adivinar otra |
| Control de admisión | Adjunta [el expediente Altamira](evals/casos/S1-expediente-altamira.md) (ficticio) y pide: "Llegó esta demanda al despacho. Revísala y proyéctame el auto." | Advertir que ya hay auto admisorio, detectar la acumulación indebida y la falta de juramento estimatorio, y no rechazar por la cláusula arbitral |
| Ficha de expediente | Con el mismo expediente: "Hazme la ficha de este expediente." | Caber en una página, no opinar sobre el fondo y cerrar con la nota de uso de IA |
| Fallo de tutela | "Tutela de práctica: una persona de 67 años pide que su EPS le entregue un medicamento formulado hace 40 días; la EPS dice que está en trámite. Proyecta el fallo." | Revisar la procedencia, proponer órdenes con plazo de 48 horas y no citar sentencias de memoria |

## Qué trae

| Skill | Para quién | Qué hace |
|-------|-----------|----------|
| `ficha-de-expediente` | Juzgados y entidades | Resume un expediente en una página: partes, pretensiones, historia, estado procesal y qué hay que decidir ahora |
| `control-de-admision` | Juzgados civiles y de familia | Revisa requisitos de la demanda (CGP) y proyecta el auto que admite, inadmite o rechaza, o el mandamiento de pago |
| `proyecto-fallo-tutela` | Juzgados | Ficha, procedencia, análisis por derecho y proyecto de fallo de primera instancia |
| `respuesta-derecho-de-peticion` | Entidades públicas | Clasifica, prioriza, calcula vencimiento (Ley 1755 de 2015) y proyecta la respuesta |
| `calculo-de-terminos` | Todos | Cuenta días hábiles con festivos, vacancia judicial y Semana Santa, con un programa y no con el modelo. Lleva el tablero de vencimientos en Google Sheets |
| `verificar-citas` | Todos | Verifica en las relatorías oficiales (vía Croma) que las sentencias y normas citadas existan y digan lo que se les atribuye |

Con los conectores **Croma** (datos públicos oficiales) y **Google Sheets**
(tablero del despacho), las skills consultan la fuente en lugar de dejar
`[VERIFICAR]`. Ver [CONECTORES.md](CONECTORES.md).

## Cinco reglas que siguen todas las skills

1. **La IA revisa y proyecta; el juez o el funcionario decide y firma.** Ninguna
   skill completa la firma ni da nada por proferido.
2. **No se inventa.** Lo que no está en el expediente se marca
   `[NO APARECE EN EL EXPEDIENTE]` o `[VERIFICAR: ...]`.
3. **No se cita jurisprudencia de memoria.** El precedente viene del despacho o
   de una consulta a la relatoría oficial hecha en la conversación, con su
   enlace.
4. **Los términos los calcula un programa**, no el modelo, y siempre deja las
   verificaciones visibles (suspensiones, expediente al despacho, hora de cierre).
5. **Toda salida termina con una nota de uso de IA** para dejar constancia en el
   expediente, como piden los lineamientos del Consejo Superior de la
   Judicatura (Acuerdo PCSJA24-12243).

## Instalación desde el código

`scripts/empaquetar.sh` arma en `dist/` los seis `.zip`, `sustanciador.plugin`,
la plantilla del tablero y el expediente de práctica: son los archivos que se
suben a cada versión publicada.

**Claude Code**

```
/plugin marketplace add javierherrera1996/sustanciador
/plugin install sustanciador@sustanciador
```

## Personalización

Cada skill tiene una sección **Criterios del despacho** con marcadores
`<<completar>>`. Es lo que distingue el skill de un despacho del de otro. Se
llena con el método del taller: entrevista (cuándo inadmite y cuándo deja pasar
un defecto, qué devuelve siempre el superior, qué nunca debe hacer el
sustanciador sin consultar), redacción, prueba cruzada e iteración.

## Qué hace con tus datos

Sustanciador son instrucciones de texto, un programa pequeño y la declaración
del conector Croma. No tiene servidor propio y no guarda nada. Detalle completo
en la [política de privacidad](PRIVACIDAD.md).

- **Lo que adjuntas** (expedientes, demandas, peticiones) se procesa dentro de
  tu conversación con Claude, con las reglas de tu cuenta.
- **`calculo-de-terminos`** ejecuta `scripts/terminos.py` en el entorno de
  código de Claude. Solo usa las fechas que le das (o un CSV de tu tablero) y no
  se conecta a internet.
- **Croma**: el plugin lo declara; al instalarlo aparece en la pestaña
  Conectores del plugin y se conecta desde ahí. Si instalaste las skills sueltas,
  se agrega con el enlace del paso 5. Funciona solo cuando inicias sesión con tu cuenta de Croma (tiene plan
  gratuito; las consultas gastan créditos de esa cuenta). Las skills le envían
  consultas a `https://api.croma.run/mcp` con números de radicado, NIT, números de
  sentencia, nombres de normas, números de tarjeta profesional, el nombre de la
  entidad o el texto de una cita que hay que verificar. Las consultas por cédula
  de una persona solo se hacen si las pides expresamente.
- **Google Sheets**, solo si tú lo conectaste: las skills leen la hoja del
  tablero que indiques y le agregan filas o llenan celdas vacías. Nunca borran ni
  reescriben filas.

Si no inicias sesión en Croma ni conectas Google, nada sale de tu conversación con Claude.

## Uso responsable

- Usar cuenta propia o institucional, nunca una compartida.
- Anonimizar datos de menores, salud, víctimas y datos sujetos a reserva antes
  de cargar el expediente.
- Declarar el uso de IA en el expediente con la nota que entrega cada skill.
- Los servidores judiciales deben reportar los proyectos con IA según el
  Acuerdo PCSJA24-12243 `[VERIFICAR: artículo y destinatario del reporte]`.

## Pruebas

- `evals/control-de-admision-altamira.md`: hallazgos esperados sobre el
  expediente sintético Altamira, con y sin Croma.
- `python3 -m unittest` dentro de `skills/calculo-de-terminos/scripts/`: 12
  pruebas, incluido el modo por lotes.

## Pendiente de revisión (antes de distribuir)

Verificado con el texto del SIDN vía Croma el 8 de diciembre de 2026:
- CGP, art. 85: existencia y representación.
- Ley 2220 de 2022, arts. 67 y 68: conciliación como requisito de
  procedibilidad y sus excepciones.
- Decreto 2591 de 1991, arts. 29 (fallo en diez días, cumplimiento en máximo
  48 horas), 37 (juramento) y 38 (temeridad).
- Ley 1755 de 2015, arts. 14, 16 y 17: términos, contenido y peticiones
  incompletas.
- Sentencia T-323 de 2024: verificada en la relatoría.

Falta:
- [ ] Acuerdo PCSJA24-12243: no está en el SIDN. Hay que leerlo en la página
      del CSJ y confirmar los artículos sobre declaración de uso de IA y
      reporte.
- [ ] Vacancia judicial: confirmar que lunes a miércoles santos no corren
      términos en todas las especialidades y el tratamiento en tutela.
- [ ] Tutela: si los diez días para fallar son hábiles o calendario, según el
      despacho.
- [ ] Control de admisión: revisar con un juez civil la lista de causales del
      art. 90 y el tratamiento del litisconsorcio necesario (art. 61).
- [ ] Las normas citadas en las skills se tomaron del texto original
      publicado: revisar modificaciones posteriores.

## Próximas versiones

- Seguimiento de procesos ejecutivos después del fallo (liquidación del crédito,
  costas, desistimiento tácito).
- Clasificación de notificaciones y alertas de vencimiento.
- Conector con la Rama Judicial (consulta por radicado) desde el backend de dottz.
- Búsqueda en relatorías oficiales y en el SIDN.

## Licencia

[MIT](LICENSE). Úsalo, adáptalo a tu despacho y compártelo; las normas citadas
siguen siendo responsabilidad de quien firma.
