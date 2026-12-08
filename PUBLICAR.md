# Publicar en el directorio de Claude

Guía para enviar Sustanciador al directorio oficial de plugins de Claude. Si lo
aprueban, cualquier persona lo instala con un botón desde Claude.

## Antes de enviar

- [ ] Un abogado revisó las normas citadas (sección "Pendiente de revisión" del
      README) y el piloto dejó sus evaluaciones.
- [ ] Leíste la [política del directorio](https://support.claude.com/en/articles/13145358-anthropic-software-directory-policy).
- [ ] El ícono `.claude-plugin/icon.png` es el definitivo. **El portal lo fija la
      primera vez que guardas o envías el plugin y después no se puede cambiar.**
- [ ] Subiste la versión en `.claude-plugin/plugin.json` y en
      `marketplace.json`, y corriste `claude plugin validate .` sin errores.
- [ ] La parte de arriba del README sirve para quien llega desde el directorio,
      no solo para los estudiantes del piloto: el README es la descripción
      pública.

## Envío

1. Conecta tu GitHub en Claude y entra a
   [claude.ai/directory/manage](https://claude.ai/directory/manage).
2. **Submit new › Plugin bundle**.
3. **Source**: Repository `javierherrera1996/sustanciador`, sin plugin path ni
   rama. **Validate**; si algo bloquea, corrígelo, sube el cambio y
   **Re-validate**.
4. **Listing details**: revisa la ficha que arma el portal con el README y
   `plugin.json`.
5. **Data handling**: respuestas sugeridas abajo.
6. **Compliance**: correo de contacto y las cuatro declaraciones.
7. **Review and submit**: deja **GitHub push webhook** y que un revisor publique
   cada versión mientras el contenido jurídico siga cambiando.

## Respuestas sugeridas para "Data handling"

| Pregunta | Respuesta |
|----------|-----------|
| ¿Lee o guarda datos personales? | Lee los que el usuario adjunta en su conversación (expedientes, demandas, peticiones), que pueden incluir datos personales. No guarda nada: no tiene servidor ni almacenamiento propio. |
| ¿Envía datos a servicios distintos de sus conectores declarados? | Su único conector declarado es Croma (`https://api.croma.run/mcp`). Además, si el usuario conectó Google Sheets en su propia cuenta de Claude, las skills leen y escriben la hoja del tablero que él indique. Detalle en PRIVACIDAD.md. |
| ¿Cuánto tiempo conserva los datos? | No conserva datos. |
| ¿Está dirigido a menores de 18 años? | No. Es para servidores judiciales, funcionarios públicos y abogados. |

## Croma

El plugin declara Croma en `.mcp.json`. En claude.ai (navegador o app de
escritorio) aparece en la pestaña Conectores del plugin y cada usuario lo conecta
con su cuenta de Croma; según la ayuda de Claude, instalar no conecta nada solo.
En Claude Code queda agregado al instalar. Los `.zip` sueltos no traen
conectores: ahí se agrega con el enlace del paso 5 del README.
