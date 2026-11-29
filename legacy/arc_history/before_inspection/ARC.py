"""ARC single entry point; legacy HTTP/export remain available."""
import sys
from legacy.builder import build_html
if 'streamlit' in sys.modules:
    from app.dashboard import run
    run()
else:
    import argparse
    import webbrowser
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
    p=argparse.ArgumentParser()
    p.add_argument('--export-html')
    p.add_argument('--port',type=int,default=8501)
    p.add_argument('--no-browser',action='store_true')
    args=p.parse_args()
    if args.export_html:
        from pathlib import Path
        Path(args.export_html).write_text(build_html(),encoding='utf-8')
    else:
        class Handler(BaseHTTPRequestHandler):
            def do_GET(self):
                if self.path!='/':
                    self.send_error(404); return
                data=build_html().encode('utf-8')
                self.send_response(200)
                self.send_header('Content-Type','text/html; charset=utf-8')
                self.send_header('Content-Length',str(len(data)))
                self.end_headers(); self.wfile.write(data)
        from core.registry_loader import version
        with ThreadingHTTPServer(('127.0.0.1',args.port),Handler) as server:
            print(f'ARC {version()} http://127.0.0.1:{args.port}',flush=True)
            if not args.no_browser: webbrowser.open(f'http://127.0.0.1:{args.port}')
            server.serve_forever()
