<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.png">
    <img alt="dummy-user: subagentes que usan tu pantalla como usuarios novatos y te dicen qué no entendieron." src="assets/banner-light.png" width="100%">
  </picture>
</p>

<p align="center">
  <a href="https://skills.sh"><img alt="Agent skill" src="https://img.shields.io/badge/agent%20skill-usabilidad-f1b82d?style=flat-square&labelColor=2b1b0f"></a>
  <img alt="Funciona con Claude Code, Codex y T3 Code" src="https://img.shields.io/badge/funciona%20con-Claude%20Code%20%C2%B7%20Codex%20%C2%B7%20T3%20Code-dce7f5?style=flat-square&labelColor=2b1b0f">
  <img alt="Niveles: leve, med y high" src="https://img.shields.io/badge/niveles-leve%20%C2%B7%20med%20%C2%B7%20high-fdfcfa?style=flat-square&labelColor=2b1b0f">
  <a href="LICENSE"><img alt="Licencia MIT" src="https://img.shields.io/badge/licencia-MIT-f1b82d?style=flat-square&labelColor=2b1b0f"></a>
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
| **Mezcla proveedores** | En T3 Code reparte las personas entre el modelo simple de cada proveedor que tengas activo (Claude, Codex, Gemini). Modelos distintos se traban en lugares distintos, igual que personas distintas. |
| **Les da metas, no botones** | Las tareas se escriben como «dale acceso a tu cajero nuevo». Si les dices dónde hacer clic, ya no pruebas si lo encuentran. |
| **Prueba sin tocar a nadie** | Arma una página con el HTML, CSS y JS reales y la API simulada. Guardar no escribe en ningún lado, y cada probador empieza de cero. |
| **Comprueba antes de creer** | Compara lo que cada probador dijo con lo que de verdad hizo. Aparta las fallas de la herramienta y reproduce cada bloqueo antes de corregir. |
| **Corrige y vuelve a probar** | Aplica los cambios y repite con probadores nuevos, para ver qué dudas desaparecieron y cuáles quedan. |
| **Compara propuestas** | Con varias versiones de una pantalla, cada probador ve una sola y el reporte las compara tarea por tarea. |
| **Respeta tu repo** | Lee `AGENTS.md` y `CLAUDE.md`. No despliega, no borra datos, no dispara envíos y no hace commits por su cuenta. |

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

| | `leve` | `med` (por defecto) | `high` |
|---|---|---|---|
| Probadores en paralelo | 1 | 3 | 5 |
| Tareas | 3, camino feliz | 4–5, una con error | 6–8: errores, vacíos, deshacer, celular |
| Rondas | 1 | 2 | 3 |
| Qué corrige | lo evidente | todo lo que no necesite backend | todo; el backend lo propone aparte |

```text
/dummy-user                         nivel med, sobre lo que estás trabajando
/dummy-user leve                    una prueba rápida
/dummy-user high el alta de usuarios
/dummy-user med https://staging.ejemplo.com/usuarios --solo-reporte
```

En Codex se invoca con `$dummy-user`. Ajustes que mandan sobre el nivel: `--personas 1,4`, `--rondas 2`, `--movil`, `--solo-reporte`.

## ✦ Las personas

| # | Persona | Cómo se comporta | Qué destapa |
|---|---|---|---|
| 1 | **Novata apurada** | No lee ayudas, hace clic en lo primero que parece. | Lo que no se entiende de un vistazo. |
| 2 | **Cajero literal** | Lee al pie de la letra, no entiende siglas ni inglés. | Jerga y textos ambiguos. |
| 3 | **Desconfiada** | Teme romper algo, busca cómo deshacer. | Acciones sin confirmación ni vuelta atrás. |
| 4 | **Mayor en celular** | Vista cansada, pantalla de 390 px. | Letra chica, poco contraste, botones pequeños. |
| 5 | **Viene de otro sistema** | Espera las palabras de su Excel o de su programa anterior. | Nombres que no coinciden con los del oficio. |
| 6 | **Solo teclado** (opcional) | Navega con Tab y Enter. | Lo que no se alcanza o no tiene nombre. |

Los oficios son de un punto de venta. Para otro rubro, la skill conserva el carácter de cada persona y le cambia el oficio por el de quien de verdad usará tu pantalla.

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

1. **Página de prueba.** El HTML, CSS y JS reales con la API simulada. Lleva una bitácora de clics y llamadas por probador, que es lo que permite comprobar qué hizo cada uno. La receta está en [`references/arnes.md`](skills/dummy-user/references/arnes.md).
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
> - *«Que un agente vea si esta pantalla se entiende.»*
> - *«Compara estas dos propuestas con usuarios novatos.»*

<details>
<summary><b>Requisitos</b></summary>

- Un agente que pueda lanzar subagentes: Claude Code (los probadores usan `haiku`), Codex, o T3 Code con sus herramientas de delegación. Cómo se lanza en cada uno está en [`references/entornos.md`](skills/dummy-user/references/entornos.md).
- Una herramienta de navegador que el subagente pueda usar: la vista previa del editor o de T3 Code, Claude in Chrome o un MCP de Playwright. Sin ella, el recorrido se hace con capturas.

</details>

<details>
<summary><b>Notas y límites</b></summary>

- Un probador que recorre una pantalla puede tardar más de 10 minutos y gastar cientos de miles de tokens, aunque use el modelo más barato. `high` avisa cuántos va a lanzar antes de arrancar.
- Un modelo simple no es una persona. Encuentra textos confusos, pasos que faltan y controles que no hacen lo que parecen. No reemplaza una prueba con tus usuarios reales.
- La bitácora solo existe en la página de prueba. En un servidor demo o una URL, la comprobación es manual.
- La página de prueba atrapa llamadas hechas con `fetch`. Si tu pantalla usa otra cosa, hay que adaptarla.
- Las instrucciones para T3 Code se escribieron contra la versión 0.1.12 (noviembre de 2026). En Codex, elegir el modelo de cada subagente depende de la versión.

</details>

<details>
<summary><b>Archivos</b></summary>

```text
skills/dummy-user/
├── SKILL.md                el flujo de la prueba, las personas y el brief
├── agents/openai.yaml      nombre y descripción para Codex
└── references/
    ├── arnes.md            la página de prueba: API simulada y bitácora
    └── entornos.md         cómo lanzar probadores en Claude Code, Codex y T3 Code
```

</details>

---

<p align="center">
  <a href="https://juliosaldana.com"><img src="assets/made-by.png" width="56" alt="Logo de Julio Saldaña"></a><br>
  <sub>Hecho por <a href="https://juliosaldana.com"><b>Julio Saldaña</b></a> · <a href="LICENSE">MIT</a></sub>
</p>
