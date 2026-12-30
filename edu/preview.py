"""Local preview of the built portal: python edu/preview.py, then open http://edu.localhost:4190"""
import http.client, http.server, mimetypes, os, pathlib, re, subprocess, tempfile
D = pathlib.Path(__file__).parent / 'dist'
API = subprocess.Popen(['php', '-S', '127.0.0.1:4191', str(D.parent / 'account/app.php')], env={**os.environ, 'EDU_DATA': os.environ.get('EDU_DATA') or tempfile.mkdtemp(prefix='edu-')}, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)   # accounts: a new empty register every time, no real mail (the code is in dev-mail.json there)
class H(http.server.BaseHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'
    def api(s):
        c = http.client.HTTPConnection('127.0.0.1', 4191); n = int(s.headers.get('Content-Length') or 0); c.request(s.command, s.path, s.rfile.read(n) if n else None, {k: v for k, v in s.headers.items() if k.lower() != 'connection'}); r = c.getresponse(); b = r.read(); s.send_response(r.status)
        for k, v in r.getheaders():
            if k.lower() in ('content-type', 'set-cookie', 'cache-control'): s.send_header(k, v)
        s.send_header('Content-Length', str(len(b))); s.end_headers(); s.wfile.write(b)
    do_POST = api
    def do_GET(s):
        if s.path.startswith('/api.php'): return s.api()
        sub = s.headers.get('Host', '').split('.')[0]; p = s.path.split('?')[0].strip('/') or 'index'; p = 'sv/index' if p == 'sv' else p; base = D / (sub if (D / sub).is_dir() else 'edu'); f = base / p; code = 200
        if not f.is_file(): f = base / (p + '.html')
        if not f.is_file(): f, code = base / '404.html', 404
        b = f.read_bytes()
        if f.suffix in ('.html', '.json'): b = re.sub(rb'https://(?:(\w+)\.)?edu\.salmanyahya\.com', lambda m: b'http://' + (m[1] or b'edu') + b'.localhost:4190', b)
        s.send_response(code); s.send_header('Content-Type', 'text/javascript' if f.suffix == '.js' else mimetypes.guess_type(f.name)[0] or 'text/plain'); s.send_header('Content-Length', str(len(b))); s.send_header('Cache-Control', 'no-store'); s.end_headers(); s.wfile.write(b)
    def log_message(s, *a): pass
try: http.server.ThreadingHTTPServer(('127.0.0.1', 4190), H).serve_forever()
finally: API.terminate()
