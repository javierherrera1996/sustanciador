# Sustanciador: guía para agentes de código

Este archivo lo leen Claude Code, Codex, Antigravity y cualquier agente que siga AGENTS.md. Sirve para trabajar en el repositorio, no para usar el plugin. Para usarlo está el `README.md`, escrito para abogados y funcionarios, no para programadores.

## Qué es
Plugin de Claude con seis skills para sustanciar en juzgados y entidades públicas de Colombia:
- `ficha-de-expediente`
- `control-de-admision`
- `proyecto-fallo-tutela`
- `respuesta-derecho-de-peticion`
- `verificar-citas`
- `calculo-de-terminos`

Cada skill es un instructivo en `skills/<nombre>/SKILL.md`. Licencia MIT, repositorio público, versión en `.claude-plugin/plugin.json`.

## Las cinco reglas de contenido
Ningún cambio puede romperlas. Están en `README.md` › "Cinco reglas que siguen todas las skills".
1. La IA revisa y proyecta; el juez o el funcionario decide y firma.
2. No se inventa: lo que falta se marca `[NO APARECE EN EL EXPEDIENTE]` o `[VERIFICAR: ...]`.
3. No se cita jurisprudencia de memoria: solo la que da el despacho o una consulta a la relatoría hecha en la conversación, con su enlace.
4. Los términos los calcula `terminos.py`, nunca el modelo.
5. Toda salida termina con una nota de uso de IA (Acuerdo PCSJA24-12243 del CSJ).

## Reglas para el agente
- **Normas:** no agregues ni cambies una norma, un artículo o una sentencia sin fuente verificable (texto oficial o relatoría). Si no la puedes verificar, déjala como `[VERIFICAR: ...]` y agrégala a `README.md` › "Pendiente de revisión".
- **Solo casos sintéticos:** nunca agregues expedientes reales, nombres de partes reales ni datos personales (Ley 1581). Los casos de prueba son sintéticos, como `evals/casos/S1-expediente-altamira.md`.
- **Es público:** todo lo que se sube queda a la vista de cualquiera. Nada de claves, correos personales ni datos de participantes del piloto.
- **Texto para usuarios:** el `README.md` y `tutorial/index.html` los leen personas no técnicas. Frases cortas, pasos numerados y nada de jerga.
- **Idioma:** español de Colombia.

## Mapa
| Ruta | Qué es |
|---|---|
| `skills/<nombre>/SKILL.md` | Instructivo de cada skill (frontmatter `name` y `description`, luego el procedimiento) |
| `skills/calculo-de-terminos/scripts/terminos.py` | Calculadora de términos judiciales y administrativos: festivos, vacancia y suspensiones. Modo por lotes con `--lote` |
| `skills/calculo-de-terminos/scripts/test_terminos.py` | 12 pruebas con `unittest` |
| `evals/` | Pruebas de comportamiento de las skills: hallazgos esperados, "falla si…" y umbral para aprobar |
| `.claude-plugin/plugin.json`, `marketplace.json` | Manifiesto y marketplace. Sube la versión en `plugin.json` cuando cambie una skill |
| `.mcp.json` | Conector Croma (`https://api.croma.run/mcp`), opcional |
| `scripts/empaquetar.sh` | Arma `dist/`: un .zip por skill, `sustanciador.plugin` y la plantilla del tablero |
| `scripts/crear_plantilla.py` | Plantilla .xlsx del tablero del despacho (pestañas Terminos y Peticiones) |
| `tutorial/index.html` | Página paso a paso del piloto |
| `CONECTORES.md`, `PRIVACIDAD.md`, `PUBLICAR.md` | Conectores, política de privacidad y guía para el directorio de Claude |

## Cómo verificar un cambio
- **Calculadora:** `cd skills/calculo-de-terminos/scripts && python3 -m unittest test_terminos.py`. Tiene que pasar 12 de 12.
- **Skill:** corre su caso de `evals/` en una conversación nueva, sin nombrar la skill, y compara con la tabla de hallazgos. Se aprueba solo si cumple el umbral y no cae en ningún "falla si…".
- **Paquete:** `scripts/empaquetar.sh` tiene que terminar sin errores. `dist/` no va a git; se sube como release.

## Antes de dar una tarea por terminada
- Si cambiaste una skill, sube la versión en `.claude-plugin/plugin.json` y revisa que el `README.md` siga describiendo bien lo que hace.
- Si tocaste una norma, actualiza `README.md` › "Pendiente de revisión".
- Corre `git status`: no debe aparecer nada de `.claude/` ni de `dist/`.
