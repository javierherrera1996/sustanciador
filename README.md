# Sustanciador

Skills de Claude para sustanciar en **juzgados y entidades públicas de
Colombia**. Cada skill es un instructivo escrito una sola vez, como el manual del
despacho: el criterio queda en un archivo de texto y la herramienta lo aplica
igual cada vez.

> **Estado: versión 0.2, piloto.** Las normas citadas están en revisión (ver
> "Pendiente de revisión"). La IA proyecta; el juez o el funcionario decide y firma.

## Cómo usarlo en tres pasos

Necesitas un plan pago de Claude (Pro, Max, Team o Enterprise).

1. **Activa la ejecución de código.** En Claude: Configuración › Capacidades ›
   *Ejecución de código y creación de archivos*.
2. **Descarga las skills** de la [última versión](https://github.com/javierherrera1996/sustanciador/releases/latest) e instálalas:
   - **Claude en el navegador o en el celular:** baja los seis `.zip` y súbelos
     uno por uno en *Personalizar › Skills*, sin descomprimirlos.
   - **App de escritorio con Cowork:** baja `sustanciador.plugin`, que trae las
     seis juntas, y agrégalo como plugin.
3. **Conecta Croma y Google (opcional).** Crea tu cuenta en Croma y conéctalo en
   Configuración › Conectores. Haz lo mismo con Google si vas a usar el tablero
   (`tablero-del-despacho.xlsx`, también en la última versión). Sin conectores,
   las skills funcionan igual y marcan `[VERIFICAR]` donde falta el dato oficial.

Después abre una conversación nueva y pide la tarea con tus palabras, sin
nombrar la skill. Usa casos de práctica o expedientes anonimizados.

**¿Estás en el piloto?** Inscríbete y deja tu evaluación en el
[formulario del piloto](https://claude.ai/artifact/1xm48biHSwNYy4Av7J43bN).

### Prueba rápida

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
