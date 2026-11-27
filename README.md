# prueba-usuario-novato

Skill de [Claude Code](https://claude.com/claude-code) para probar si una pantalla se entiende. Lanza subagentes con el modelo más simple, cada uno con la personalidad de un usuario sin experiencia. Usan la pantalla sin ver el código, reportan dónde dudaron y qué preguntarían, y Claude corrige y vuelve a probar.

Sirve para dashboards, paneles de administración y apps web: sobre el proyecto en el que estás trabajando, un cambio reciente o una URL.

## Instalación

Para usarla en todos tus proyectos:

```sh
git clone https://github.com/wincrack07/prueba-usuario-novato.git
mkdir -p ~/.claude/skills
cp -r prueba-usuario-novato/skills/prueba-usuario-novato ~/.claude/skills/
```

Para un solo repo, cópiala en `.claude/skills/` de ese repo y súbela con él.

## Uso

```
/prueba-usuario-novato                       # nivel med, sobre lo que estás trabajando
/prueba-usuario-novato leve                  # una prueba rápida
/prueba-usuario-novato high el alta de usuarios
/prueba-usuario-novato med https://staging.ejemplo.com/usuarios --solo-reporte
```

También se activa sola cuando pides cosas como «pruébalo como alguien que no sabe» o «que un agente vea si esto se entiende».

| | leve | med (por defecto) | high |
|---|---|---|---|
| Probadores en paralelo | 1 | 3 | 5 |
| Tareas | 3 | 4–5, una con error | 6–8 con errores, vacíos y celular |
| Rondas | 1 | 2 | 3 |
| Qué corrige | lo evidente | todo lo que no necesite backend | todo; el backend lo propone aparte |

Ajustes que mandan sobre el nivel: `--personas 1,4`, `--rondas 2`, `--movil`, `--solo-reporte`.

## Personas

1. **Novata apurada**: no lee ayudas, hace clic en lo primero que parece.
2. **Cajero literal**: lee al pie de la letra, no entiende siglas ni inglés.
3. **Desconfiada**: teme romper algo, busca cómo deshacer.
4. **Mayor en celular**: vista cansada, pantalla de 390 px.
5. **Viene de otro sistema**: espera las palabras de su Excel o de su POS anterior.
6. **Solo teclado** (opcional).

## Cómo prueba

Por orden de preferencia:

1. Una página de prueba con el HTML, CSS y JS reales y la API simulada, donde guardar no toca a nadie.
2. El servidor local del proyecto, en su modo demo.
3. Una URL, en solo lectura.

Las tareas se escriben como metas de negocio («dale acceso a tu cajero nuevo») y nunca nombran botones. Si no hay un navegador que el subagente pueda usar, el recorrido se hace con capturas.

Respeta las reglas de seguridad del repo (`AGENTS.md`, `CLAUDE.md`): no despliega, no borra datos y no dispara envíos.

## Requisitos

- Claude Code con subagentes. Los probadores usan `haiku`.
- Opcional: una herramienta de navegador (vista previa, Claude in Chrome o Playwright MCP).

## Licencia

[MIT](LICENSE)
