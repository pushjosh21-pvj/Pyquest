#!/usr/bin/env python3
"""PyQuest local server: play PyQuest with your own Python (Termux, Linux, macOS, Windows).

Usage:
    python pyquest_server.py            # then open http://127.0.0.1:8765
    python pyquest_server.py --port 9000
    python pyquest_server.py --lan      # let other devices on your Wi-Fi play (runs their code on this machine!)

Keep index.html (or pyquest.html) in the same folder as this file.
"""
import argparse
import http.server
import importlib.metadata as md
import json
import os
import platform
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = next((os.path.join(HERE, n) for n in ('index.html', 'pyquest.html') if os.path.exists(os.path.join(HERE, n))), os.path.join(HERE, 'index.html'))
TIMEOUT = 20
SENTINEL = '@@PYQUEST-RESULT@@'
PKGS = {'numpy': 'numpy', 'pandas': 'pandas', 'scikit-learn': 'scikit-learn', 'pydantic': 'pydantic'}


def load_harness():
    html = open(PAGE, encoding='utf-8').read()
    m = re.search(r'<script type="text/python" id="harness">(.*?)</script>', html, re.S)
    if not m:
        sys.exit(f'{os.path.basename(PAGE)} does not contain the PyQuest harness. Is it the right file?')
    return m.group(1)


def package_versions():
    out = {}
    for key, dist in PKGS.items():
        try:
            out[key] = md.version(dist)
        except md.PackageNotFoundError:
            out[key] = None
    try:
        import sqlite3
        out['sqlite3'] = sqlite3.sqlite_version
    except ImportError:
        out['sqlite3'] = None
    return out


RUNNER = None


def run_code(payload):
    """Run one submission in a fresh interpreter so crashes and endless loops can't hurt the server."""
    try:
        proc = subprocess.run(
            [sys.executable, '-I', '-c', RUNNER],
            input=json.dumps(payload), capture_output=True, text=True,
            timeout=TIMEOUT, cwd=tempfile.gettempdir(),
        )
    except subprocess.TimeoutExpired:
        return {'ok': False, 'tests': [], 'stdout': '',
                'error': f'Stopped after {TIMEOUT} seconds. Is there a loop that never ends?'}
    for line in reversed(proc.stdout.splitlines()):
        if line.startswith(SENTINEL):
            return json.loads(line[len(SENTINEL):])
    tail = (proc.stderr or proc.stdout or '').strip()[-1500:]
    return {'ok': False, 'tests': [], 'stdout': '', 'error': 'Python crashed:\n' + tail}


class Handler(http.server.BaseHTTPRequestHandler):
    server_version = 'PyQuest/1.0'

    def _send(self, code, body, ctype):
        data = body.encode('utf-8') if isinstance(body, str) else body
        self.send_response(code)
        self.send_header('Content-Type', ctype)
        self.send_header('Content-Length', str(len(data)))
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        self.wfile.write(data)

    def _json(self, obj, code=200):
        self._send(code, json.dumps(obj), 'application/json; charset=utf-8')

    def do_GET(self):
        path = self.path.split('?')[0]
        if path in ('/', '/index.html', '/pyquest.html'):
            self._send(200, open(PAGE, 'rb').read(), 'text/html; charset=utf-8')
        elif path == '/api/ping':
            self._json({'pyquest': 1, 'python': platform.python_version(),
                        'executable': sys.executable, 'packages': package_versions()})
        else:
            self._send(404, 'Not found', 'text/plain')

    def do_POST(self):
        if self.path.split('?')[0] != '/api/run':
            return self._send(404, 'Not found', 'text/plain')
        size = int(self.headers.get('Content-Length') or 0)
        if size > 1_000_000:
            return self._json({'ok': False, 'tests': [], 'stdout': '', 'error': 'Code too large'}, 413)
        try:
            payload = json.loads(self.rfile.read(size) or b'{}')
        except ValueError:
            return self._json({'ok': False, 'tests': [], 'stdout': '', 'error': 'Bad request'}, 400)
        self._json(run_code(payload))

    def log_message(self, fmt, *args):
        if '/api/run' in (args[0] if args else ''):
            sys.stderr.write('  ran code  %s\n' % self.log_date_time_string())


def main():
    global RUNNER
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--port', type=int, default=8765)
    ap.add_argument('--lan', action='store_true', help='listen on all interfaces (other devices can run code here)')
    args = ap.parse_args()
    if not os.path.exists(PAGE):
        sys.exit(f'Put index.html next to this script ({HERE}).')
    RUNNER = load_harness() + (
        '\nimport sys as _s, json as _j\n'
        '_d = _j.load(_s.stdin)\n'
        f'print({SENTINEL!r} + _q_run(_d["setup"], _d["code"], _j.dumps(_d.get("tests", [])), _d.get("mode", "run")))\n'
    )
    host = '0.0.0.0' if args.lan else '127.0.0.1'
    httpd = http.server.ThreadingHTTPServer((host, args.port), Handler)
    print(f'PyQuest server on Python {platform.python_version()}')
    for k, v in package_versions().items():
        print(f'  {k:13} {v or "NOT INSTALLED"}')
    print(f'\nOpen  http://127.0.0.1:{args.port}  in your browser.')
    if args.lan:
        print('LAN mode: anyone on your network who opens this page can run Python on this device.')
    print('Press Ctrl+C to stop.\n')
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print('\nBye!')


if __name__ == '__main__':
    main()
