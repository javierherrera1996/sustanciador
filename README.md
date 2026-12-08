# Sustanciador

Skills de Claude para sustanciar en **juzgados y entidades públicas de
Colombia**. Cada skill es un instructivo escrito una sola vez, como el manual del
despacho: el criterio queda en un archivo de texto y la herramienta lo aplica
igual cada vez.

> **Estado: versión 0.1, borrador.** Antes de distribuirlo, un abogado debe
> revisar las normas citadas en cada skill (ver "Pendiente de revisión").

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

## Instalación

**Claude.ai (cuenta personal o institucional)**

1. Activar *Ejecución de código y creación de archivos* en Configuración.
2. Correr `scripts/empaquetar.sh` (o usar los `.zip` de `dist/`).
3. En *Personalizar > Skills*, subir cada `.zip` de `dist/` y activarlo.
4. Abrir una conversación nueva y pedir la tarea sin nombrar el skill.

**Claude Code o Cowork**

```
/plugin marketplace add ~/dev/sustanciador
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
