# Cómo lanzar a los probadores en cada entorno

La prueba es la misma en todos lados: un probador por persona, el modelo más simple, solo el brief. Lo que cambia es
la herramienta para lanzarlo y el navegador que tiene. Lee solo la sección de donde estás corriendo.

Si las instrucciones del entorno dicen otra cosa sobre cómo llamar a sus herramientas, mandan ellas: están al día con
la versión instalada.

## Qué es «el modelo más simple»

El nivel rápido y barato de cada proveedor, con la opción de razonamiento en su valor más bajo.

- Pistas en el nombre: `haiku`, `flash`, `mini`, `lite`, `nano`.
- Si el nombre es un código que no dice nada, no adivines: mira la descripción que da el entorno, la documentación
  del proveedor, o pregunta cuál es el modelo rápido.
- Usa cuentas de suscripción. Una instancia de API que cobra por token, solo con permiso del usuario.

## Claude Code

- Herramienta `Agent`, con `model: "haiku"` y el brief como `prompt`. Lanza a todos en un solo mensaje para que
  corran en paralelo.
- Navegador: la vista previa del editor, Claude in Chrome o un MCP de Playwright. El subagente hereda las
  herramientas de la sesión. Si alguna se carga bajo demanda, dile en el brief cómo cargarla.
- Recorrido por capturas: sigue la conversación con el mismo probador usando `SendMessage` con su id.

## Codex

- Usa su herramienta de subagentes (`spawn_agent`) con el modelo más rápido que ofrezca y el esfuerzo de
  razonamiento más bajo, y espera a que terminen.
- Si tu versión no deja elegir modelo por subagente, baja solo el esfuerzo y deja el brief intacto. Dilo en los
  límites de la prueba: un modelo fuerte adivina más y encuentra menos.
- Navegador: el que tenga la sesión (el navegador de Codex o un MCP de Playwright). Sin navegador, recorrido por
  capturas.

## T3 Code

T3 Code deja mandar cada probador a un proveedor distinto. Úsalo: es lo más parecido a tener personas distintas.

1. **Mira qué hay.** Llama a `orchestrator_capabilities` una vez. Sirven las instancias con `canRunChildTask` en
   verdadero y `constraints` vacío. Para mandar un probador a un proveedor distinto del tuyo, esa instancia necesita
   `canRunCrossProviderChildTask`.
2. **Escoge el modelo simple de cada instancia** y el valor más bajo de su opción de razonamiento. El nombre de la
   opción cambia por proveedor (`effort` en Claude, `reasoningEffort` en Codex, `thought_level` en Gemini): usa el
   `id` y los `values` que aparecen en `options` de ese modelo. Escríbela siempre, porque si la omites el probador
   hereda tu esfuerzo.
3. **Reparte las personas** entre proveedores. Con tres probadores y tres proveedores, uno en cada uno. Si varias
   instancias son cuentas del mismo proveedor, cuentan como una para repartir.
4. **Lanza cada probador** con `delegate_task`:
   - `task`: el brief completo. El hijo no ve tu conversación.
   - `target`: `providerInstanceId`, `model` y `options` tomados del paso 1.
   - `role: "test"`, `isolation: "shared"` (el probador no edita archivos), `mode: "async"`.
   - `title` con la persona, y un `clientRequestId` fijo por probador y ronda, para que un reintento no lo duplique.
5. **No consultes el estado en bucle.** T3 te despierta cuando un probador termina o pregunta algo. Entonces lee su
   reporte con `task_status`.
6. **Si el probador es de tu mismo proveedor** y tu herramienta nativa de subagentes puede usar el modelo simple,
   úsala en vez de `delegate_task`.

Navegador en T3 Code: las herramientas `preview_*`. Pide en el brief que cada probador abra su propia pestaña con su
dirección (`?probador=N`), que no toque las de otros y que la cierre al terminar. Un hijo de otro proveedor puede no
tener navegador: agrega al brief «si no tienes una herramienta para abrir y usar páginas, dilo de inmediato y no
sigas». Con ese probador, haz el recorrido por capturas.

Recorrido por capturas en T3 Code: sigue con el mismo probador mandando cada captura con `t3_thread_send` a su
`childThreadId`. Cada envío a un hilo hijo que ya terminó arranca una tarea nueva y devuelve su `taskId`.

## Otros agentes

- **Con subagentes** (Cursor, OpenCode y similares): el modelo más rápido que ofrezcan, con el brief y nada más.
- **Sin subagentes:** no hagas tú de probador. Ya viste el código, así que no puedes verlo como alguien nuevo.
  Lanza otro agente como proceso aparte, sin interacción, con el brief y un recorrido por capturas (por ejemplo
  `claude -p --model haiku` o `codex exec`). Si tampoco se puede, dilo y entrega solo las tareas y el brief para que
  alguien los corra.
