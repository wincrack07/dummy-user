---
name: dummy-user
description: Prueba de usabilidad con subagentes que actúan como usuarios novatos (el «dummy user» o «usuario tonto») sobre una pantalla o flujo del proyecto en el que se está trabajando, un cambio reciente, varias propuestas de diseño o una URL. Lanza probadores con el modelo más simple y personalidades distintas, en rondas; comprueba lo que reportan, entrega qué no entenderían y qué preguntarían, y aplica las correcciones. Niveles leve, med (por defecto) y high. Úsala cuando pidan probar algo «como usuario», «como alguien que no sabe», «que lo pruebe un agente», «pásale el dummy user», una prueba de usabilidad, ver si una pantalla o propuesta se entiende, comparar propuestas con usuarios, o validar un flujo de un dashboard, panel de administración o app web, aunque no digan «skill» ni «usabilidad». No es para pruebas unitarias, e2e de regresión ni revisión de código.
argument-hint: "[leve|med|high] [pantalla, ruta o URL] [--solo-reporte]"
---

# Dummy user: prueba con usuario novato

Un modelo simple que no ve el código se parece mucho a una persona que abre la pantalla por primera vez: lee literal,
no adivina la intención del programador y se traba con la jerga. Sus dudas son señales reales de diseño. Esta skill
convierte eso en un ciclo: probar → comprobar → corregir → volver a probar.

Quien orquesta (tú) prepara todo, comprueba y corrige. Los probadores solo usan la pantalla y cuentan lo que les pasa.

## Uso

`/dummy-user [nivel] [objetivo] [--solo-reporte]` (en Codex, `$dummy-user`), o en lenguaje natural («pruébalo leve»,
«haz una prueba high de Configuración → Usuarios»).

- **nivel**: `leve`, `med` (por defecto) o `high`.
- **objetivo**: si no se dice, es lo que se está trabajando en la conversación o el diff de la rama actual contra su
  base. También puede ser una pantalla o flujo del proyecto («el alta de usuarios»), una URL o varias propuestas de
  la misma pantalla (ver «Si hay varias propuestas»).
- **--solo-reporte**: reporta sin tocar el código.
- Ajustes opcionales que mandan sobre el nivel: `--personas 1,4`, `--rondas 2`, `--movil`.

## Niveles

| | leve | med (por defecto) | high |
|---|---|---|---|
| Probadores en paralelo | 1 | 3 | 5 (+1 de teclado si el navegador lo permite) |
| Personas | 1 | 1, 2, 3 (la 3 en celular) | 1 a 5 (la 4 en celular) |
| Tareas | 3, camino feliz | 4–5, una con error | 6–8: errores, vacíos, deshacer, celular |
| Rondas | 1: probar y corregir | 2: probar, corregir, volver a probar | 3; en la tercera solo vuelven quienes siguieron trabados |
| Qué se corrige | solo lo evidente (textos, orden, nombres) | todo lo que no necesite backend | todo; lo de backend se propone aparte |
| Ejecuciones del probador | 1 | hasta 6 | hasta 13 |

Un probador que recorre una pantalla con el navegador puede tardar más de 10 minutos y gastar cientos de miles de
tokens, aunque sea el modelo más barato. Por eso el brief le pone un tope de intentos por tarea, y en `high` avisas en
una línea cuántos probadores y rondas vas a lanzar antes de arrancar.

## Las personas

Cada probador es una persona distinta. Su voz y sus límites son lo que hace útil el reporte, así que dáselos completos.

1. **Novata apurada**: dueña de un negocio pequeño. Poca paciencia, no lee textos de ayuda, hace clic en lo primero
   que parece correcto.
2. **Cajero literal**: primer trabajo con sistemas. Lee cada palabra al pie de la letra, no entiende siglas ni
   palabras en inglés y se asusta con los mensajes en rojo.
3. **Desconfiada**: le da miedo romper algo. Lee todo, busca cómo deshacer y no guarda si no está segura. Reporta lo
   que le da miedo.
4. **Mayor en celular**: más de 60 años, vista cansada, pantalla de 390 px. Reporta letra chica, poco contraste,
   botones pequeños y lo que no ve sin hacer scroll.
5. **Viene de otro sistema**: gerente que usaba Excel u otro programa. Espera sus propias palabras («perfil»,
   «turno», «cajero») y compara todo con lo que conoce.
6. **Solo teclado** (opcional en high): navega con Tab y Enter. Reporta lo que no alcanza o lo que no tiene nombre.

Los oficios de la lista son de un punto de venta. Si el producto es de otro rubro, conserva el carácter de cada
persona (apurada, literal, desconfiada, vista cansada, viene de otro sistema) y cámbiale el oficio y las palabras por
los de quien de verdad usará la pantalla: recepcionista de una clínica, profesor, contadora. Sácalo del repo o
pregúntalo si no está claro.

## Paso 1: entender qué se prueba

1. Lee las instrucciones del repo (`AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING`). Sus reglas de seguridad (cuenta de
   prueba, no desplegar, no borrar datos, no disparar envíos) mandan sobre esta skill.
2. Ubica el objetivo: la conversación, `git diff` contra la rama base, la pantalla nombrada o la URL. Anota qué flujos
   toca.
3. Escribe las tareas como **metas de negocio**, en palabras de la persona: «tu cajero nuevo empieza mañana, dale
   acceso para cobrar». Nunca nombres botones, secciones ni términos técnicos: si se los das, ya no estás probando si
   los encuentra.
4. Para ti (no para el probador) anota **cómo se comprueba** cada tarea: qué debe quedar guardado o qué debe verse
   al final. Pide resultados que se noten: «cambia el color a verde» sobre una pantalla roja se puede comprobar;
   cambiar un rojo por otro casi igual, no.

## Paso 2: preparar dónde prueban

En este orden de preferencia:

1. **Página de prueba (arnés)** con el HTML, CSS y JS reales y la API simulada. Es lo más seguro, porque guardar no
   toca a nadie, y lo único que te deja comprobar después qué hizo cada probador. La receta, con el código de la
   API simulada y la bitácora, está en [references/arnes.md](references/arnes.md).
2. **Servidor local del proyecto**, en su modo de prueba o demo y con la cuenta de prueba que indiquen sus
   instrucciones. Si ese modo usa datos reales, guardar escribe de verdad: escoge tareas que no borren ni envíen
   nada.
3. **La URL que te den** (staging, preview, producción): solo lectura. El probador se detiene antes del botón final y
   lo describe.

Tres cosas que arruinan una prueba si no las cuidas:

- **Cada probador empieza de cero.** Si dos comparten el estado, el segundo encuentra las tareas ya hechas. Dale a
  cada uno su propia dirección (`?probador=2`) y su propia pestaña. En un servidor demo con datos compartidos, lanza
  de uno en uno o reparte tareas que no se pisen.
- **Datos creíbles y tranquilos.** Nombres reales, algún caso raro (vacío, nombre largo, registro viejo). Quita
  alarmas que no son parte de la prueba, como «impresora sin conexión»: el probador las reporta como error de la
  pantalla.
- **Probarla tú primero.** Abre la página y haz una tarea antes de lanzar a nadie. Un arnés roto produce reportes
  sobre el arnés.

**Cómo interactúa el probador.** Con las herramientas de navegador que tenga la sesión (vista previa del editor, el
navegador integrado, la vista previa de T3 Code, Claude in Chrome o un MCP de Playwright). Que el usuario pida esta
prueba cuenta como pedir trabajo en el navegador. Si el subagente no tiene un navegador interactivo, haz un **recorrido por capturas**:

- tú pintas cada estado de la pantalla y le pasas la imagen;
- el probador dice qué haría;
- tú ejecutas esa acción, le pasas el siguiente estado y sigues la conversación con el mismo probador.

Para el celular, usa 390 px de ancho.

## Paso 3: lanzar a los probadores

- Lanza un subagente por persona, todos en paralelo, con el **modelo más simple disponible** y el esfuerzo de
  razonamiento más bajo. Esto manda aunque el repo pida otro modelo para subagentes de lectura: aquí la simpleza es
  justamente lo que se busca. Las correcciones las haces tú, con el modelo de la sesión.
- Cómo se lanza depende de dónde corres. En Claude Code, la herramienta Agent con `model: "haiku"`. En Codex, en T3
  Code o en otro agente, sigue [references/entornos.md](references/entornos.md).
- Si tienes varios proveedores a la mano (por ejemplo en T3 Code), reparte las personas entre el modelo simple de
  cada uno. Modelos distintos se traban en lugares distintos, igual que personas distintas. Entre rondas, deja cada
  persona en el mismo modelo, para que la diferencia venga de tu corrección y no del cambio de modelo.
- Dale solo el brief de abajo. No le pases código, el diff, documentación ni qué cambió.
- Cada ronda usa probadores nuevos, para que no recuerden la ronda anterior.

### Brief del probador (cópialo y llena las llaves)

```
Eres {persona: nombre y descripción completa de la lista}. Es tu primera vez en esta pantalla y nadie te
explicó nada.

Cómo entras: {URL propia de este probador / servidor demo / URL dada, o «te iré mostrando capturas»}.
{Si aplica: usa una pantalla de 390 px de ancho.}
Trabaja en tu propia pestaña y no la cierres. Si la pierdes, abre la misma dirección y anótalo.

Reglas:
- Solo usas lo que una persona ve y toca: mirar la pantalla, hacer clic, escribir, desplazarte. No leas
  código, archivos ni documentación, y no uses herramientas que lean el HTML o ejecuten JavaScript para
  encontrar cosas que no están a la vista.
- Actúa como tu persona: si eres apurada, lees por encima; si eres desconfiada, lees todo.
- Narra lo que piensas en cada paso: «busco…», «creo que esto es…», «no sé qué significa…».
- Si algo no se entiende, no lo adivines como experta: anótalo como duda.
- Si tras unos 10 pasos no avanzas en una tarea, ríndete, anótalo y pasa a la siguiente. Una persona real
  ya se habría ido.
- No digas que terminaste una tarea si no viste en la pantalla la prueba de que quedó hecha. Di qué viste.
- {Si es arnés: puedes guardar todo. Si es demo: puedes guardar, pero no borres ni envíes nada.
   Si es una URL real: detente antes de cualquier botón final y describe qué ibas a hacer.}

Tareas (son metas, a propósito no te digo dónde hacer clic):
1. {tarea}
2. {tarea}
…

Entrega este reporte, en español y sin palabras técnicas:

## Por tarea
- ¿La terminaste? (sí / con dudas / no, me rendí) y qué viste que lo confirma
- Pasos que diste, incluidos los clics equivocados
- Dónde dudaste y cuánto (poco / bastante / me rendí)
- Palabras o etiquetas que no entendiste, copiadas tal cual
- Preguntas que le harías a soporte
- Lo que esperabas que pasara y no pasó

## Al final
- Las 5 cosas más confusas, de la peor a la menos grave
- Lo que te resultó fácil (para que no lo cambien)
- En una frase: ¿volverías a usar esta pantalla tú sola o pedirías ayuda?
- Problemas que no son de la pantalla: la pestaña se perdió, una herramienta falló, algo que no pudiste
  probar
```

### Si hay varias propuestas

Cuando el objetivo son dos o más versiones de la misma pantalla, cada probador ve **una sola**. Quien ya resolvió la
tarea en la primera versión llega enseñado a la segunda y la hace parecer mejor de lo que es.

- Lanza la misma persona una vez por propuesta, cada una con su dirección y sin saber que existen otras.
- Usa las mismas tareas en todas, para poder comparar.
- En el reporte final, compara por tarea: en cuál se terminó, en cuál hubo menos dudas y qué palabras fallaron en
  cada una. Recomienda una, o qué tomar de cada una.

## Paso 4: comprobar y consolidar

Un modelo simple a veces dice que terminó sin haberlo logrado, o falla por culpa de la herramienta y no de la
pantalla. Antes de creerle:

1. **Compara lo que dijo con lo que pasó.** Revisa la bitácora del arnés o el estado final contra tu criterio de
   cada tarea. Marca cada una como: lograda, lograda con dudas, no lograda, o **dijo que sí y no quedó**. Esta
   última es un hallazgo grave: la pantalla hizo creer que el cambio se guardó.
2. **Aparta lo que no es de la pantalla**: pestaña perdida, herramienta que falló, datos del entorno de prueba. Va
   en «límites de la prueba», no en hallazgos.
3. **Reproduce tú cada bloqueo** en la pantalla antes de tocar código. Si no lo puedes reproducir, anótalo como «no
   reproducido» y no lo corrijas.

Después junta los reportes y quita duplicados. Para cada hallazgo anota: qué pasó (en palabras del usuario, con el
texto exacto de la pantalla), quién lo sufrió, en qué tarea, la gravedad (**bloquea**, **confunde** o **molesta**) y
el tipo (texto confuso, falta un paso o un dato, el control no hace lo que parece, no se encuentra, ruido que sobra).

Separa la señal del ruido. Lo que traba a varias personas es real. Lo que bloquea aunque sea a una, también. Una
duda menor de una sola persona puede ser ruido: anótala, pero no la persigas.

## Paso 5: corregir (salvo `--solo-reporte`)

- Primero quita, reordena o renombra; después, si hace falta, agrega. Si una pantalla necesita un texto de ayuda para
  entenderse, el problema es el diseño.
- Respeta las reglas del repo: compatibilidad con lo legacy, sin cambios de backend si no son necesarios (los que sí,
  se proponen aparte), textos en todos los idiomas del proyecto y pruebas.
- Actualiza las pruebas que cambien y corre los chequeos del repo (tests, lint, tipos).
- Commit, push y PR siguen el flujo de la conversación y del repo. Esta skill no los hace por su cuenta.
- En `leve`, corrige solo lo evidente y deja el resto en el reporte.

## Paso 6: rondas siguientes

Vuelve a probar con las mismas personas y tareas, con probadores nuevos y el estado en cero, sobre la versión
corregida. Compara: qué dudas desaparecieron, cuáles quedan y si apareció alguna nueva. Para antes del máximo de
rondas si ya no quedan hallazgos que bloqueen o confundan.

## Reporte final

Entrégalo con esta forma:

```
# Dummy user · {pantalla} · nivel {nivel}
Dónde: {arnés / servidor demo / URL} · Probadores: {n} ({personas y modelo de cada una}) · Rondas: {n}

## Por ronda
| Ronda | Tareas logradas (comprobadas) | Dijeron que sí y no quedó | Dudas | Bloqueos |

## Hallazgos
| # | Qué pasó (en palabras del usuario) | Quién | Gravedad | ¿Corregido? | Cómo |

## Sin corregir
- {hallazgo}: {por qué: necesita backend / es una decisión de producto / no reproducido / ruido}

## Lo que funcionó (no tocar)

## Límites de la prueba
- {lo que no se probó, fallas de herramienta, lo que no se pudo comprobar}

## Cambios aplicados
- {archivos} · Pruebas del repo: {resultado}
```

Con varias propuestas, agrega antes de «Hallazgos» una tabla de tareas por propuesta y tu recomendación.
