"""Локальный сервер для запуска приложения в браузере: python3 serve.py"""
import http.server, socketserver, os, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'app', 'src', 'main', 'assets'))
class H(http.server.SimpleHTTPRequestHandler): pass
H.extensions_map.update({'.wasm': 'application/wasm', '.js': 'text/javascript', '.woff2': 'font/woff2'})
port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
with socketserver.TCPServer(('', port), H) as s:
    print(f'Открой http://localhost:{port}'); s.serve_forever()
