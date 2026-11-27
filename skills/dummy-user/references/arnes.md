# El arnés: una página de prueba donde guardar no toca a nadie

El arnés es un archivo HTML que pinta la pantalla real con datos inventados. Sirve para tres cosas: que los
probadores puedan guardar sin miedo, que cada uno empiece de cero, y que tú puedas comprobar después qué hizo cada
uno de verdad.

## Cómo armarlo

1. **Pinta la vista real.** Usa el HTML, el CSS y el JS del proyecto, no una maqueta. Si la vista sale de una
   plantilla del servidor (PHP, Blade, ERB, Jinja), ejecútala una vez con datos de ejemplo y guarda el HTML que
   produce. Si es una app de componentes, monta el componente real en una página suelta.
2. **Simula la API** con el bloque de abajo, puesto antes de los scripts de la app.
3. **Guárdalo en el scratchpad** de la sesión, nunca dentro del repo, y sírvelo con un servidor estático local (por
   ejemplo `python3 -m http.server 8765` en esa carpeta). Abrirlo como `file://` rompe algunos `fetch`.
4. **Pruébalo tú** con una tarea completa antes de lanzar probadores.

## La API simulada y la bitácora

```html
<script>
  // Datos de partida: creíbles, con algún caso raro, sin alarmas que no sean parte de la prueba.
  const DATOS_INICIALES = {
    usuarios: [
      { id: 1, nombre: 'María Fernanda Quintero de la Rosa', rol: 'Gerente' },
      { id: 2, nombre: 'Luis', rol: 'Cajero' },
    ],
  };

  // Una ruta por llamada que hace la pantalla: recibe el estado y el cuerpo, devuelve la respuesta.
  const RUTAS = {
    'GET /api/usuarios': (estado) => estado.usuarios,
    'POST /api/usuarios': (estado, cuerpo) => {
      const nuevo = { id: estado.usuarios.length + 1, ...cuerpo };
      estado.usuarios.push(nuevo);
      return nuevo;
    },
  };

  (() => {
    // Cada probador entra con su dirección: arnes.html?probador=2
    const quien = new URLSearchParams(location.search).get('probador') || '0';
    // El estado vive en memoria: recargar la página es empezar de cero, y nadie pisa a nadie.
    const estado = structuredClone(DATOS_INICIALES);
    const bitacora = [];
    const anotar = (entrada) => {
      bitacora.push({ hora: new Date().toISOString(), ...entrada });
      // La bitácora sí se guarda, con una llave por probador, para que la leas cuando terminen.
      try { localStorage.setItem('bitacora-' + quien, JSON.stringify(bitacora)); } catch {}
    };

    window.fetch = async (url, opciones = {}) => {
      const metodo = (opciones.method || 'GET').toUpperCase();
      const ruta = new URL(url, location.href).pathname;
      const cuerpo = typeof opciones.body === 'string' ? JSON.parse(opciones.body || 'null') : null;
      const responder = RUTAS[metodo + ' ' + ruta];
      anotar({ tipo: 'api', metodo, ruta, cuerpo, simulada: Boolean(responder) });
      if (!responder) {
        return new Response(JSON.stringify({ error: 'ruta no simulada' }), { status: 404 });
      }
      return new Response(JSON.stringify(responder(estado, cuerpo)), {
        status: 200,
        headers: { 'Content-Type': 'application/json' },
      });
    };

    // Clics, incluidos los equivocados: es lo que el probador olvida contar.
    addEventListener('click', (evento) => {
      const el = evento.target.closest('button, a, input, select, summary, [role]') || evento.target;
      const texto = (el.innerText || el.value || el.getAttribute('aria-label') || '').trim().slice(0, 60);
      anotar({ tipo: 'clic', en: el.tagName.toLowerCase(), texto });
    }, true);

    // Para ti, desde la consola o la herramienta de navegador. El probador no lo ve.
    window.__prueba = { quien, estado, bitacora };
    anotar({ tipo: 'inicio' });
  })();
</script>
```

Si la pantalla usa `XMLHttpRequest`, axios sobre XHR o formularios que recargan la página, el bloque no los atrapa:
intercepta ese mecanismo, o usa el servidor demo del proyecto.

## Cómo comprobar

Cuando los probadores terminen, abre cualquier página del mismo servidor y lee las bitácoras:

```js
Object.keys(localStorage)
  .filter((llave) => llave.startsWith('bitacora-'))
  .map((llave) => [llave, JSON.parse(localStorage.getItem(llave))]);
```

Para cada tarea, busca en la bitácora de ese probador la llamada que la demuestra (por ejemplo, un
`POST /api/usuarios` con el nombre pedido). Lo que hay que mirar:

- **Dijo que sí y no hay llamada:** la pantalla le hizo creer que guardó. Hallazgo grave.
- **Muchos clics antes de la llamada correcta:** ahí dudó, lo cuente o no.
- **Llamadas a rutas no simuladas** (`simulada: false`): el arnés está incompleto. Arréglalo y repite; ese reporte
  no cuenta.
- **Varios `inicio` del mismo probador:** recargó o perdió la pestaña, y empezó de cero.

Antes de cada ronda nueva, borra las bitácoras (`localStorage.clear()`) o usa números de probador nuevos.

## Sin arnés

En el servidor demo o en una URL no hay bitácora. Comprueba mirando el estado final tú mismo: abre la pantalla,
busca lo que la tarea pedía dejar hecho y compáralo con lo que el probador dijo. En una URL de solo lectura no hay
nada que comprobar más allá de si encontró el camino: dilo en los límites de la prueba.
