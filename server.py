"""Serve only the application. No server-side song storage."""
import os
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
class App(BaseHTTPRequestHandler):
    def do_GET(self):
        path=self.path.split('?')[0]
        if path not in ('/','/index.html','/healthz'):
            return self.send_error(404)
        data=b'ok' if path=='/healthz' else Path(__file__).with_name('index.html').read_bytes()
        self.send_response(200)
        self.send_header('Content-Type','text/html; charset=utf-8')
        self.send_header('Content-Length',str(len(data)))
        self.send_header('Content-Security-Policy',"default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; media-src data: blob:; img-src data:; frame-ancestors 'none'; base-uri 'none'; form-action 'none'")
        self.send_header('Cache-Control','no-cache')
        self.end_headers()
        self.wfile.write(data)
if __name__=='__main__':
    ThreadingHTTPServer(('0.0.0.0',int(os.getenv('PORT','8080'))),App).serve_forever()
