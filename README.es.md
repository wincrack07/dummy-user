<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark-es.png">
    <img alt="dummy-user: subagentes que usan tu pantalla como usuarios novatos y te dicen qué no entendieron." src="assets/banner-light-es.png" width="100%">
  </picture>
</p>

<p align="center">
  <a href="https://skills.sh"><img alt="Agent skill" src="https://img.shields.io/badge/agent%20skill-usabilidad-f1b82d?style=flat-square&labelColor=2b1b0f"></a>
  <img alt="Funciona con Claude Code, Codex y T3 Code" src="https://img.shields.io/badge/funciona%20con-Claude%20Code%20%C2%B7%20Codex%20%C2%B7%20T3%20Code-dce7f5?style=flat-square&labelColor=2b1b0f">
  <img alt="Niveles: light, med y high" src="https://img.shields.io/badge/niveles-light%20%C2%B7%20med%20%C2%B7%20high-fdfcfa?style=flat-square&labelColor=2b1b0f">
  <a href="LICENSE"><img alt="Licencia MIT" src="https://img.shields.io/badge/licencia-MIT-f1b82d?style=flat-square&labelColor=2b1b0f"></a>
</p>

<p align="center">
  <a href="README.md">English</a> · <b>Español</b>
</p>

<p align="center">
  <b>Un modelo simple que no ve tu código se parece mucho a quien abre tu pantalla por primera vez.</b>
</p>

```bash
npx skills add wincrack07/dummy-user
```

Después, en [Claude Code](https://claude.com/claude-code), Codex o un hilo de [T3 Code](https://github.com/pingdotgg/t3code): **«pásale el dummy user a esta pantalla»**, o `/dummy-user`.

---

## ✦ Qué hace

|   |   |
|---|---|
| **Lanza usuarios novatos** | Un subagente por persona, con el modelo más simple disponible. Usan la pantalla sin ver el código, el diff ni la documentación. |
| **Pregunta quiénes son tus usuarios** | Tres preguntas cortas antes de empezar: quién usa la pantalla, qué tanto usa computadoras y dónde la usa. Te ofrece lo que supone a partir del repo, así que basta con un «sí». Con eso arma las personas a la medida. |
| **Mezcla proveedores** | En T3 Code te pregunta cuáles de tus cuentas y modelos usar, y reparte las personas entre ellos (Claude, Codex, Gemini). Modelos distintos se traban en lugares distintos, igual que personas distintas. |
| **Les da metas, no botones** | Las tareas se escriben como «dale acceso a tu cajero nuevo». Si les dices dónde hacer clic, ya no pruebas si lo encuentran. |
| **Prueba sin tocar a nadie** | Arma una página con el HTML, CSS y JS reales y la API simulada. Guardar no escribe en ningún lado, y cada probador empieza de cero. |
| **Comprueba antes de creer** | Compara lo que cada probador dijo con lo que de verdad hizo. Aparta las fallas de la herramienta y reproduce cada bloqueo antes de corregir. |
| **Corrige y vuelve a probar** | Aplica los cambios y repite con probadores nuevos, para ver qué dudas desaparecieron y cuáles quedan. |
| **Compara propuestas** | Con varias versiones de una pantalla, cada probador ve una sola y el reporte las compara tarea por tarea. |
| **Compara con la original** | Con `comparar`, las mismas personas usan la pantalla como estaba y como la estás haciendo ahora, y el reporte dice, tarea por tarea, si la nueva es mejor y qué empeoró. |
| **Respeta tu repo** | Lee `AGENTS.md` y `CLAUDE.md`. No despliega, no borra datos, no dispara envíos y no hace commits por su cuenta. |

## ✦ Una prueba real

Una pantalla de personal para el punto de venta de una tienda pequeña, escrita como suelen salir los primeros borradores. Nivel `med`: tres probadores, cuatro tareas, dos rondas. Corrida en T3 Code 0.1.12. La pantalla y los reportes están en inglés.

<table>
<tr>
<td width="50%"><b>Antes</b><br><img src="examples/staff-screen/before.png" alt="La pantalla de personal antes: códigos de rol, una columna Scope con números, iconos sin nombre y el error ERR_PIN_CONFLICT (409)"></td>
<td width="50%"><b>Después de la ronda 1</b><br><img src="examples/staff-screen/after.png" alt="La pantalla de personal después: cada permiso en palabras, botones con nombre y un mensaje que confirma qué se guardó"></td>
</tr>
</table>

| Ronda | Tareas guardadas de verdad | Dijeron «listo» y no quedó guardado | Palabras que no entendieron |
|---|---|---|---|
| 1 · antes | 4 de 12 | 8 | 16 |
| 2 · después de corregir | 12 de 12 | 0 | 4 |

En la ronda 1, dos de los tres probadores hicieron todas las tareas en pantalla y las reportaron como terminadas. Ninguno presionó `Sync`, así que no se guardó nada. Lo mostró la bitácora; sus reportes, no.

> *«The red `ERR_PIN_CONFLICT (409)` message with no explanation of what to do.»* Cajero literal, ronda 1
>
> *«The green confirmation messages say exactly what happened, including the new code.»* Novata apurada, ronda 2

Lo que la prueba no mostró sirve igual: ningún probador hizo un clic equivocado en ninguna ronda, el hilo hijo de Codex no tuvo navegador y un hijo delegado se negó a seguir el brief. Todo está en los límites del reporte.

La página, la página corregida y el reporte completo están en [`examples/staff-screen`](examples/staff-screen).

## ✦ Cómo corre una prueba

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#fdfcfa','primaryTextColor':'#2b1b0f','primaryBorderColor':'#2b1b0f','lineColor':'#6f6259','edgeLabelBackground':'#fdfcfa','fontFamily':'Figtree, ui-sans-serif, system-ui, sans-serif','fontSize':'16px'}}}%%
flowchart TB
  subgraph prep [" "]
    direction LR
    A([1 · Entender<br/>objetivo · tareas · criterio]) --> B([2 · Preparar<br/>página de prueba]) --> C{{3 · Lanzar<br/>un probador por persona}}
  end
  subgraph ciclo [" "]
    direction LR
    D([4 · Comprobar<br/>dicho contra hecho]) --> E([5 · Corregir<br/>quitar antes que agregar]) -. siguen trabados .-> F([6 · Otra ronda<br/>probadores nuevos]) -.-> G([Reporte<br/>hallazgos · cambios · límites])
    E --> G
  end
  prep --> ciclo

  classDef base fill:#fdfcfa,stroke:#2b1b0f,stroke-width:2px,color:#2b1b0f;
  classDef lead fill:#f1b82d,stroke:#2b1b0f,stroke-width:2px,color:#2b1b0f;
  classDef sky fill:#dce7f5,stroke:#2b1b0f,stroke-width:2px,color:#2b1b0f;
  class A,B,D,E,G base;
  class C lead;
  class F sky;
  style prep fill:none,stroke:none;
  style ciclo fill:none,stroke:none;
```

## ✦ Niveles

| | `light` | `med` (por defecto) | `high` |
|---|---|---|---|
| Probadores en paralelo | 1 | 3 | 5 |
| Tareas | 3, camino feliz | 4–5, una con error | 6–8: errores, vacíos, deshacer, celular |
| Rondas | 1 | 2 | 3 |
| Qué corrige | lo evidente | todo lo que no necesite backend | todo; el backend lo propone aparte |

```text
/dummy-user                         nivel med, sobre lo que estás trabajando
/dummy-user leve                    una prueba rápida (leve es lo mismo que light)
/dummy-user high el alta de usuarios
/dummy-user med https://staging.ejemplo.com/usuarios --solo-reporte
```

En Codex se invoca con `$dummy-user`. Ajustes que mandan sobre el nivel: `--personas 1,4`, `--rondas 2`, `--movil`, `--solo-reporte`, `--sin-preguntas` (o sus formas en inglés: `--rounds`, `--mobile`, `--report-only`, `--no-questions`).

## ✦ Comparar con la original

```text
/dummy-user comparar                      la pantalla de la rama base contra tu árbol de trabajo
/dummy-user comparar leve --antes v2.3
/dummy-user comparar --antes https://app.ejemplo.com/usuarios --solo-reporte
```

- **Original y nueva.** La nueva es tu árbol de trabajo tal como está, con los cambios sin commit. La original es la de la rama base, o el commit, la rama o la URL que pases con `--antes`. Se saca con `git show` o con un worktree aparte, así que tu trabajo a medias nunca se guarda en un stash ni se cambia de rama.
- **Mismas condiciones.** Las dos versiones tienen los mismos datos, tareas y ancho, y cada persona corre en el mismo modelo en las dos, para que la diferencia venga de la pantalla.
- **Probadores a ciegas.** Cada persona prueba las dos versiones, con un probador distinto en cada una. Las versiones llevan nombres neutros, así que ningún probador sabe cuál es la vieja, ni que existe otra.
- **Primero los retrocesos.** El reporte da un veredicto por tarea (mejor, igual, peor) y pone primero lo que empeoró: una tarea que ya no se logra, una palabra que dejó de entenderse, más clics para lo mismo.
- **Se corrige la nueva.** La original es la medida y no se toca. Las rondas siguientes prueban solo la nueva, contra los resultados de la primera ronda de la original.

La primera ronda lanza el doble de probadores, uno por persona y versión. El detalle está en [`references/compare.md`](skills/dummy-user/references/compare.md).

## ✦ Las personas

| # | Persona | Cómo se comporta | Qué destapa |
|---|---|---|---|
| 1 | **Novata apurada** | No lee ayudas, hace clic en lo primero que parece. | Lo que no se entiende de un vistazo. |
| 2 | **Cajero literal** | Lee al pie de la letra, no entiende siglas ni inglés. | Jerga y textos ambiguos. |
| 3 | **Desconfiada** | Teme romper algo, busca cómo deshacer. | Acciones sin confirmación ni vuelta atrás. |
| 4 | **Mayor en celular** | Vista cansada, pantalla de 390 px. | Letra chica, poco contraste, botones pequeños. |
| 5 | **Viene de otro sistema** | Espera las palabras de su Excel o de su programa anterior. | Nombres que no coinciden con los del oficio. |
| 6 | **Solo teclado** (opcional) | Navega con Tab y Enter. | Lo que no se alcanza o no tiene nombre. |

Los oficios son de un punto de venta y están de ejemplo. La skill pregunta quién usa de verdad tu pantalla, conserva el carácter de cada persona y le da el oficio, las palabras y el dispositivo reales. Puede agregar una persona que la lista no tiene, como alguien que lee en un segundo idioma. Con `--sin-preguntas` se las salta y trabaja a partir del repo.

## ✦ Dónde prueban

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#fdfcfa','primaryTextColor':'#2b1b0f','primaryBorderColor':'#2b1b0f','lineColor':'#6f6259','edgeLabelBackground':'#fdfcfa','fontFamily':'Figtree, ui-sans-serif, system-ui, sans-serif','fontSize':'16px'}}}%%
flowchart LR
  P([página de prueba<br/>guardan todo]) -- si no se puede armar --> S([servidor demo<br/>guardan, no borran])
  S -- si no hay --> U([URL real<br/>solo lectura])
  P -. sin navegador para el subagente .-> K([recorrido<br/>por capturas])

  classDef ok fill:#dce7f5,stroke:#2b1b0f,stroke-width:2px,color:#2b1b0f;
  classDef mid fill:#f1b82d,stroke:#2b1b0f,stroke-width:2px,color:#2b1b0f;
  classDef stop fill:#2b1b0f,stroke:#2b1b0f,stroke-width:2px,color:#fdfcfa;
  classDef off fill:#e7e0d6,stroke:#6f6259,stroke-width:2px,color:#4b3b2f,stroke-dasharray:5 4;
  class P ok;
  class S mid;
  class U stop;
  class K off;
```

1. **Página de prueba.** El HTML, CSS y JS reales con la API simulada. Un servidor pequeño que viene con la skill anota los clics y las llamadas de cada probador, que es lo que permite comprobar qué hizo cada uno. La receta está en [`references/harness.md`](skills/dummy-user/references/harness.md).
2. **Servidor local del proyecto**, en su modo demo y con la cuenta de prueba que indiquen sus instrucciones.
3. **Una URL**, en solo lectura: el probador se detiene antes del botón final y describe qué iba a hacer.

## ✦ Instalar

<table>
<tr><td><b>skills CLI</b></td><td>

```bash
npx skills add wincrack07/dummy-user
```

</td></tr>
<tr><td><b>Manual</b></td><td>

Copia la carpeta `skills/dummy-user` a la carpeta de skills de tu agente: `~/.claude/skills/`, `~/.codex/skills/` o `~/.agents/skills/`. Para compartirla con un repo, a su `.claude/skills/` o `.agents/skills/`.

</td></tr>
</table>

En T3 Code no se instala aparte: la usa el agente de cada hilo, así que basta con tenerla en el proveedor con el que orquestas.

**También se activa sola con frases como:**

> - *«Pásale el dummy user a esta pantalla.»*
> - *«Pruébalo como alguien que no sabe.»*
> - *«Compara estas dos propuestas con usuarios novatos.»*
> - *«Compara cómo estaba esta pantalla con cómo va quedando.»*

La skill está escrita en inglés y trabaja en el idioma de tu pantalla: con una interfaz en español, los probadores, las tareas y el reporte van en español. El brief en español ya viene incluido.

<details>
<summary><b>Requisitos</b></summary>

- Un agente que pueda lanzar subagentes: Claude Code (los probadores usan `haiku`), Codex, o T3 Code con sus herramientas de delegación. Cómo se lanza en cada uno está en [`references/environments.md`](skills/dummy-user/references/environments.md).
- Una herramienta de navegador que el subagente pueda usar: la vista previa del editor o de T3 Code, Claude in Chrome o un MCP de Playwright. Sin ella, el recorrido se hace con capturas.
- Python 3 para el servidor de la página de prueba. Solo usa la biblioteca estándar.

</details>

<details>
<summary><b>Notas y límites</b></summary>

- Un probador que recorre una pantalla grande puede tardar más de 10 minutos y gastar cientos de miles de tokens, aunque use el modelo más barato. `high` avisa cuántos va a lanzar antes de arrancar.
- Un modelo simple no es una persona. Encuentra textos confusos, pasos que faltan y controles que no hacen lo que parecen. No reemplaza una prueba con tus usuarios reales.
- La bitácora solo existe en la página de prueba. En un servidor demo o una URL, la comprobación es manual.
- La página de prueba atrapa llamadas hechas con `fetch`. Si tu pantalla usa otra cosa, hay que adaptarla.
- Las instrucciones para T3 Code se escribieron contra la versión 0.1.12 (noviembre de 2026). Ahí, un hilo hijo de Codex no tuvo navegador, así que esa persona se movió a otro proveedor. En Codex, elegir el modelo de cada subagente depende de la versión.

</details>

<details>
<summary><b>Archivos</b></summary>

```text
skills/dummy-user/
├── SKILL.md                    el flujo de la prueba, las personas y el brief
├── agents/openai.yaml          nombre y descripción para Codex
├── scripts/harness_server.py   sirve la página de prueba y anota lo que hace cada probador
└── references/
    ├── harness.md              la página de prueba: API simulada y bitácora
    ├── environments.md         cómo lanzar probadores en Claude Code, Codex y T3 Code
    ├── compare.md              comparar: la pantalla original contra la nueva
    └── brief-es.md             el brief y las personas en español
examples/staff-screen/          la prueba real de arriba: antes, después y reporte
```

</details>

---

<p align="center">
  <a href="https://juliosaldana.com"><img src="assets/made-by.png" width="56" alt="Logo de Julio Saldaña"></a><br>
  <sub>Hecho por <a href="https://juliosaldana.com"><b>Julio Saldaña</b></a> · <a href="LICENSE">MIT</a></sub>
</p>
