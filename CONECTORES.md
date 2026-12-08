# Conectores: Croma y Google Sheets

Las skills funcionan sin conectores: dejan marcadores `[VERIFICAR: ...]` donde
falta un dato oficial. Con los conectores, Claude consulta la fuente y deja el
enlace.

## Qué hace cada conector en cada skill

| Skill | Croma | Google Sheets |
|-------|-------|---------------|
| `verificar-citas` | Busca cada sentencia en las relatorías de la Corte Suprema, la Corte Constitucional y el Consejo de Estado, y cada norma en el SIDN. Coteja el texto citado | — |
| `control-de-admision` | Actuaciones por radicado, salario mínimo del año (Banco de la República), existencia y representación (RUES, CGP art. 85) y tarjeta profesional del apoderado (SIRNA) | Registra el término para subsanar |
| `proyecto-fallo-tutela` | Precedente candidato de la Corte Constitucional, datos de la entidad accionada y, solo a pedido del juez, otras tutelas del accionante o su afiliación en salud | Registra el vencimiento para fallar y para impugnar |
| `respuesta-derecho-de-peticion` | Entidad competente para remitir (SIGEP) y texto de normas | Bandeja de peticiones: clasifica, prioriza y calcula vencimientos en lote |
| `ficha-de-expediente` | Actuaciones registradas en la Consulta de Procesos | Registra los términos que están corriendo |
| `calculo-de-terminos` | — | Tablero de vencimientos y "¿qué vence esta semana?" |

## Cómo activarlos

**Croma**
1. En Claude.ai, ir a *Configuración > Conectores*.
2. Agregar "Croma | The API for government data" e iniciar sesión.

Claude Code usa los mismos conectores de la cuenta de Claude.ai.

**Google Sheets**
1. Conectar Google (Drive o Sheets) en *Configuración > Conectores*, con
   permiso para editar hojas.
2. Descargar `tablero-del-despacho.xlsx` de la [última versión](https://github.com/javierherrera1996/sustanciador/releases/latest) e importarlo en Google Drive
   (*Nuevo > Subir archivo* y luego *Abrir con Hojas de cálculo de Google*), o
   hacer una copia del tablero de ejemplo.
3. Pegar el enlace de la hoja en la sección "Criterios del despacho" de
   `calculo-de-terminos` y en "Criterios de la entidad" de
   `respuesta-derecho-de-peticion`.

La plantilla tiene tres pestañas: `Terminos`, `Peticiones` e `Instrucciones`.
Los encabezados grises los llena el despacho y los azules, Claude.

**Alertas diarias.** La columna `alerta` no se actualiza sola. Se puede
programar una tarea en Claude cada día hábil a las 7:00, con este pedido:
"Revisa el tablero del despacho, actualiza las alertas y dime qué vence esta
semana".

## Privacidad

- **Croma es un servicio externo.** Lo que se consulta (radicados, NIT,
  números de tarjeta profesional) sale de la cuenta de Claude hacia Croma.
  Úselo solo si su despacho o entidad lo permite.
- Las consultas por cédula de personas naturales se hacen solo si el usuario
  las pide expresamente. Sus resultados no van en la versión pública de una
  providencia.
- El tablero debe estar en una cuenta institucional, no en una personal.
  - En él basta el radicado y la actuación.
  - No se escriben nombres de partes en tutelas ni datos de salud o de menores.
- Claude solo agrega filas o llena celdas vacías en la hoja. No borra filas.

## Límites conocidos (probados el 8 de diciembre de 2026)

- **"No aparece" no significa "no existe".** Una relatoría puede estar
  incompleta. Por eso las skills dicen "no aparece en la relatoría consultada"
  y dan la fecha de corte.
- **El SIDN trae el texto original de cada norma.** Las modificaciones,
  derogatorias e inexequibilidades aparecen en la lista `related` y deben
  revisarse. Ejemplo: el art. 40 del Decreto 2591 de 1991 fue declarado
  inexequible (C-543 de 1992).
- **El SIDN no trae los acuerdos del CSJ que suspenden términos.** Tampoco
  trae el PCSJA24-12243. Las suspensiones se siguen verificando a mano.
- **La Consulta de Procesos solo muestra procesos públicos** y las primeras 40
  actuaciones.
- **La búsqueda libre por número puede devolver otras sentencias.** Hay que
  confirmar el número exacto o usar la consulta directa por número.
