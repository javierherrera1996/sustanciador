# Política de privacidad de Sustanciador

Sustanciador es un plugin de Claude hecho por Javier Herrera: instrucciones de
texto (skills), un programa local para contar términos y la declaración del
conector Croma. No tiene servidor ni base de datos propios.

## Qué datos recoge el plugin

Ninguno. El autor no recibe, no ve y no guarda lo que escribes ni lo que
adjuntas al usar las skills.

## Por dónde pasan tus datos

- **Claude.** Tus conversaciones y los documentos que adjuntas los trata
  Anthropic según la configuración y la política de privacidad de tu cuenta de
  Claude.
- **Programa de términos.** `calculo-de-terminos` ejecuta
  `scripts/terminos.py` en el entorno de código de Claude. Solo usa las fechas
  que le das o el CSV de tu tablero, y no se conecta a internet.
- **Croma** (`https://api.croma.run/mcp`). El plugin declara este conector. Si
  lo activas e inicias sesión con tu cuenta de Croma, las skills le envían
  consultas: números de radicado, NIT, números de sentencia, nombres de normas,
  números de tarjeta profesional, nombres de entidades o el texto de una cita
  por verificar. Las consultas por cédula de una persona solo se hacen si las
  pides expresamente. Croma trata esas consultas según su
  [política de privacidad](https://usecroma.com/privacy).
- **Google Sheets**, solo si lo conectaste tú en tu cuenta de Claude: las
  skills leen la hoja del tablero que indiques y le agregan filas o llenan
  celdas vacías. Google trata esos datos según tu cuenta de Google.

## Recomendaciones

Anonimiza los datos de menores, salud y víctimas, y los sujetos a reserva,
antes de adjuntar un expediente. Usa una cuenta propia o institucional, nunca
una compartida.

## Contacto

Preguntas o solicitudes sobre esta política: abre un *issue* en
[github.com/javierherrera1996/sustanciador](https://github.com/javierherrera1996/sustanciador/issues).

Última actualización: 8 de diciembre de 2026.
