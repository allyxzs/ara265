"""Servidor local 127.0.0.1:2650 (http.server, só stdlib)."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import planejar, DEMO_DADOS, PORTA, mascarar
from .web import pagina
def resumo(r):
    return {**r,"lista_compras_itens":len(r["lista_compras"])}
class Handler(BaseHTTPRequestHandler):
    def _send(self,code,body,ctype="application/json; charset=utf-8"):
        data=body.encode() if isinstance(body,str) else body
        self.send_response(code); self.send_header("Content-Type",ctype)
        self.send_header("Content-Length",str(len(data))); self.end_headers(); self.wfile.write(data)
    def do_GET(self):
        if self.path=="/": self._send(200,pagina(),"text/html; charset=utf-8")
        elif self.path=="/api/health": self._send(200,json.dumps({"ok":True,"agente":"ara265","porta":PORTA}))
        elif self.path=="/api/demo": self._send(200,json.dumps(resumo(planejar(DEMO_DADOS)),ensure_ascii=False))
        else: self._send(404,json.dumps({"erro":"rota não encontrada"}))
    def do_POST(self):
        if self.path!="/api/planejar": return self._send(404,json.dumps({"erro":"rota não encontrada"}))
        try:
            dados=json.loads(self.rfile.read(int(self.headers.get("Content-Length",0))) or b"{}")
            self._send(200,json.dumps(resumo(planejar(dados)),ensure_ascii=False))
        except Exception as e: self._send(400,json.dumps({"erro":mascarar(e)},ensure_ascii=False))
    def log_message(self,*a): pass
def serve(porta=PORTA):
    print(f"ARA 265 em http://127.0.0.1:{porta} (Ctrl+C para sair)")
    ThreadingHTTPServer(("127.0.0.1",porta),Handler).serve_forever()
