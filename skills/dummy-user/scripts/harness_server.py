#!/usr/bin/env python3
"""Serve a dummy-user test harness and record what each tester really did.

Serves the files in a folder on 127.0.0.1 and accepts POST /__log?tester=<id>,
appending each JSON body as one line to <log-dir>/tester-<id>.jsonl. It does not
list folders or serve the logs, so a tester cannot find other pages or read what
other testers did.

    python3 harness_server.py <folder> [--port 8765] [--log-dir <folder>/logs]

Standard library only. Stop it with Ctrl+C.
"""
import argparse
import functools
import http.server
import json
import pathlib
import re
import sys
import urllib.parse

MAX_BODY = 64 * 1024


class Handler(http.server.SimpleHTTPRequestHandler):
    log_dir = None

    def list_directory(self, path):
        self.send_error(404, "Not found")
        return None

    def send_head(self):
        path = pathlib.Path(self.translate_path(self.path)).resolve()
        if path == self.log_dir or self.log_dir in path.parents:
            self.send_error(404, "Not found")
            return None
        return super().send_head()

    def end_headers(self):
        # A corrected page must show up in the next round without a stale copy.
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def do_POST(self):
        url = urllib.parse.urlsplit(self.path)
        if url.path != "/__log":
            self.send_error(404, "Only POST /__log is accepted")
            return
        tester = urllib.parse.parse_qs(url.query).get("tester", ["0"])[0]
        tester = re.sub(r"[^A-Za-z0-9_-]", "", tester)[:40] or "0"
        length = int(self.headers.get("Content-Length") or 0)
        if length > MAX_BODY:
            self.send_error(413, "Log entry too large")
            return
        raw = self.rfile.read(length).decode("utf-8", "replace")
        try:
            entry = json.loads(raw)
        except ValueError:
            entry = {"raw": raw}
        self.log_dir.mkdir(parents=True, exist_ok=True)
        with open(self.log_dir / f"tester-{tester}.jsonl", "a", encoding="utf-8") as out:
            out.write(json.dumps(entry, ensure_ascii=False) + "\n")
        self.send_response(204)
        self.end_headers()

    def log_message(self, *args):
        pass


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("folder", help="Folder with the harness page")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--log-dir", help="Where to write tester-<id>.jsonl (default: <folder>/logs)")
    args = parser.parse_args()

    folder = pathlib.Path(args.folder).resolve()
    if not folder.is_dir():
        sys.exit(f"Not a folder: {folder}")
    Handler.log_dir = pathlib.Path(args.log_dir).resolve() if args.log_dir else folder / "logs"
    handler = functools.partial(Handler, directory=str(folder))
    with http.server.ThreadingHTTPServer(("127.0.0.1", args.port), handler) as server:
        print(f"Harness: http://127.0.0.1:{args.port}/  ·  logs: {Handler.log_dir}", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
