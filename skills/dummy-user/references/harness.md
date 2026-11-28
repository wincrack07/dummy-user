# The harness: a test page where saving touches nobody

The harness is an HTML file that renders the real screen with made-up data. It does three things: testers can save without fear, each one starts from zero, and you can check afterwards what each one really did.

## How to build it

1. **Render the real view.** Use the project's HTML, CSS and JS, not a mock-up. If the view comes from a server template (PHP, Blade, ERB, Jinja), run it once with sample data and keep the HTML it produces. If it is a component app, mount the real component on a standalone page.
2. **Simulate the API** with the block below, placed before the app's scripts.
3. **Keep it in the session's scratchpad,** never inside the repository, and serve it with the script that ships with this skill:

   ```bash
   python3 scripts/harness_server.py <harness folder> --port 8765
   ```

   It serves the folder on `127.0.0.1` and writes each tester's actions to `<harness folder>/logs/tester-<id>.jsonl`. It does not list the folder or serve the logs, so a tester cannot find other pages or read what others did. Keep your notes outside the folder anyway. Opening the page as `file://` breaks some `fetch` calls and records nothing.
4. **Try it yourself** with one full task before launching testers, then delete the log that left behind.

## The simulated API and the action log

```html
<script>
  // Starting data: believable, with a few odd cases, and no alarms that are not part of the test.
  const INITIAL_DATA = {
    users: [
      { id: 1, name: 'María Fernanda Quintero de la Rosa', role: 'Manager' },
      { id: 2, name: 'Luis', role: 'Cashier' },
    ],
  };

  // One route per call the screen makes: it gets the state and the body, and returns the response.
  // For an error, return fail(status, body), so the error tasks can be tested too.
  const fail = (status, body) => ({ __status: status, body });
  const ROUTES = {
    'GET /api/users': (state) => state.users,
    'POST /api/users': (state, body) => {
      if (!body.name) return fail(422, { error: 'Name is required' });
      const user = { id: state.users.length + 1, ...body };
      state.users.push(user);
      return user;
    },
  };

  (() => {
    // Each tester comes in with their own address: harness.html?tester=2
    const who = new URLSearchParams(location.search).get('tester') || '0';
    // State lives in memory: reloading the page starts from zero, and nobody steps on anybody.
    const state = structuredClone(INITIAL_DATA);
    const entries = [];
    const log = (entry) => {
      const full = { time: new Date().toISOString(), ...entry };
      entries.push(full);
      // harness_server.py keeps one file per tester, whatever browser the tester used.
      try {
        navigator.sendBeacon('/__log?tester=' + encodeURIComponent(who), JSON.stringify(full));
      } catch {}
    };

    window.fetch = async (url, options = {}) => {
      const method = (options.method || 'GET').toUpperCase();
      const path = new URL(url, location.href).pathname;
      const body = typeof options.body === 'string' ? JSON.parse(options.body || 'null') : null;
      const respond = ROUTES[method + ' ' + path];
      if (!respond) {
        log({ type: 'api', method, path, body, simulated: false });
        return new Response(JSON.stringify({ error: 'route not simulated' }), { status: 404 });
      }
      const result = respond(state, body);
      const failed = Boolean(result && result.__status);
      const status = failed ? result.__status : 200;
      log({ type: 'api', method, path, body, status, simulated: true });
      return new Response(JSON.stringify(failed ? result.body : result), {
        status,
        headers: { 'Content-Type': 'application/json' },
      });
    };

    const describe = (el) =>
      (el.innerText || el.getAttribute('aria-label') || el.name || el.id || '').trim().slice(0, 60);

    // Clicks, including the wrong ones: this is what the tester forgets to mention.
    addEventListener('click', (event) => {
      const el = event.target.closest('button, a, input, select, summary, [role]') || event.target;
      log({ type: 'click', on: el.tagName.toLowerCase(), text: describe(el) });
    }, true);

    // What was typed or chosen, once the field is left.
    addEventListener('change', (event) => {
      const el = event.target;
      const value = el.type === 'checkbox' ? el.checked : String(el.value).slice(0, 80);
      log({ type: 'change', field: describe(el), value });
    }, true);

    // For you, from the console or the browser tool. The tester does not see it.
    window.__test = { who, state, entries };
    log({ type: 'start' });
  })();
</script>
```

If the screen uses `XMLHttpRequest`, axios over XHR, or forms that reload the page, the block does not catch them: intercept that mechanism, or use the project's demo server.

Do not put passwords or real personal data in the starting data: the log records what is typed.

## How to check

When the testers finish, read `logs/tester-<id>.jsonl`. For each task, look in that tester's log for the call that proves it (for example, a `POST /api/users` with the requested name). What to look for:

- **Said yes and there is no call:** the screen made them believe they saved. A serious finding.
- **Many clicks before the right call:** that is where they hesitated, whether they mention it or not.
- **Calls to routes that are not simulated** (`"simulated": false`): the harness is incomplete. Fix it and repeat; that report does not count.
- **Several `start` entries from one tester:** they reloaded or lost the tab, and started from zero.

Before each new round, delete the logs or use new tester numbers.

## Without a harness

On the demo server or a URL there is no log. Check by looking at the final state yourself: open the screen, find what the task asked to leave done, and compare it with what the tester said. On a read-only URL there is nothing to check beyond whether they found the way: say so under the limits of the test.
