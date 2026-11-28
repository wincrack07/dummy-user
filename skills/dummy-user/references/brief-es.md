# Brief y personas en español

Para pantallas en español. Es el mismo brief de `SKILL.md`, ya escrito como lo leería un probador hispanohablante. Usa
este en vez de traducir el otro sobre la marcha.

## Las personas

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

Los oficios son de un punto de venta y están de ejemplo: quiénes son estas personas en la vida real lo dice el
usuario.

## Preguntas para armar las personas

Antes de escribir las tareas, pregunta una sola vez, en un solo mensaje, y ofrece para cada una lo que supones a
partir del repo, para que baste con un «sí» o con corregir una palabra:

1. **¿Quién usa esta pantalla?** Su oficio, en palabras del usuario: cajera, recepcionista de clínica, profesor.
2. **¿Qué tanto usa computadoras?** Es el primer sistema que usa, usa apps todos los días, o es experta en otro
   programa.
3. **¿Dónde y cómo la usa?** En un escritorio, en el celular, en una tablet en el mostrador; con calma o con
   clientes esperando.

No preguntes si el usuario ya describió a sus usuarios, o si pasó `--personas` o `--sin-preguntas`. En `leve`,
pregunta solo si el repo no dice nada de quién usa la pantalla. Con las respuestas, conserva el carácter de cada
persona (apurada, literal, desconfiada, vista cansada, viene de otro sistema) y dale el oficio, las palabras, el
dispositivo y el nivel reales. En el reporte, di de dónde salió cada persona: de las respuestas, del repo o de una
suposición tuya.

## Brief del probador (cópialo y llena las llaves)

```
El usuario pidió una prueba de usabilidad de esta pantalla con usuarios novatos simulados, y tú eres uno de
los probadores. {Si es arnés: es una página de prueba local con datos inventados; nada de lo que hagas ahí
le llega a nadie.}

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

## Reporte final en español

```
# Dummy user · {pantalla} · nivel {nivel}
Dónde: {arnés / servidor demo / URL} · Probadores: {n} ({personas y modelo de cada una}) · Rondas: {n}
Quiénes son las personas: {oficio, nivel y dispositivo} · De dónde salió: {respuestas del usuario / repo / supuesto}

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

## Reporte de comparación en español

Con `comparar`, en vez del reporte anterior. Cómo se arma la comparación está en [compare.md](compare.md).

```
# Dummy user · comparar · {pantalla} · nivel {nivel}
Original: {commit, rama o URL} · Nueva: {árbol de trabajo en {rama}, con cambios sin commit / URL}
Dónde: {páginas de prueba / servidores demo / URLs, solo lectura} · Probadores: {n} por versión ({personas y modelo de cada una}) · Rondas: {n}
Quiénes son las personas: {oficio, nivel y dispositivo} · De dónde salió: {respuestas del usuario / repo / supuesto}

## Veredicto
{Una o dos frases: ¿la versión nueva es más fácil de usar que la original?, y dónde es peor.}

## Tarea por tarea
| Tarea | Original | Nueva, ronda 1 | Nueva, última ronda | Veredicto |
| 1. {tarea} | {1 de 3 logradas · 14 clics} | {3 de 3 · 6 clics} | {…} | {mejor} |

## Retrocesos
| # | Qué pasó (en palabras del usuario) | Quién | Gravedad | ¿Corregido? | Cómo |

## En las dos versiones
- {lo que confundía en la original y sigue confundiendo en la nueva}

## Lo que mejoró (no tocar)

## Sin corregir
- {hallazgo}: {por qué}

## Límites de la prueba
- {incluido lo que no fue igual en los dos lados}

## Cambios aplicados
- {archivos} · Pruebas del repo: {resultado}
```

Los veredictos por tarea son **mejor**, **igual**, **peor**, **solo en la nueva** y **solo en la original**.
