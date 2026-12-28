"""Local preview of the built portal: python edu/preview.py, then open http://edu.localhost:4190"""
import http.server, mimetypes, pathlib, re
D = pathlib.Path(__file__).parent / 'dist'
class H(http.server.BaseHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'
    def do_GET(s):
        sub = s.headers.get('Host', '').split('.')[0]; p = s.path.split('?')[0].strip('/') or 'index'; p = 'sv/index' if p == 'sv' else p; base = D / (sub if (D / sub).is_dir() else 'edu'); f = base / p; code = 200
        if not f.is_file(): f = base / (p + '.html')
        if not f.is_file(): f, code = base / '404.html', 404
        b = f.read_bytes()
        if f.suffix in ('.html', '.json'): b = re.sub(rb'https://(?:(\w+)\.)?edu\.salmanyahya\.com', lambda m: b'http://' + (m[1] or b'edu') + b'.localhost:4190', b)
        s.send_response(code); s.send_header('Content-Type', 'text/javascript' if f.suffix == '.js' else mimetypes.guess_type(f.name)[0] or 'text/plain'); s.send_header('Content-Length', str(len(b))); s.send_header('Cache-Control', 'no-store'); s.end_headers(); s.wfile.write(b)
    def log_message(s, *a): pass
http.server.ThreadingHTTPServer(('127.0.0.1', 4190), H).serve_forever()
