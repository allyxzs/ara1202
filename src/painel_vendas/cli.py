import json,sys
from http.server import BaseHTTPRequestHandler,HTTPServer
from .core import DEMO,panel,grafico_svg
from .web import PAGINA
PORTA=12020
def demo_text():
    d=panel(DEMO); t=d["team"]; top=d["sellers"][0]; last=d["sellers"][-1]
    return (f"ARA 1202 Sales Dashboard — demo (fictional team) (2026-12-17)\n"
      f"Team: {t['sold']:.0f}/{t['target']:.0f} ({t['attainmentPct']}%) · Projected: {t['projected']:.0f} · Day {d['day']}/{d['daysInPeriod']}\n"
      f"Top: {top['name']} {top['attainmentPct']:.0f}% · Needs pace: {last['name']} {last['neededPerDay']}/day")
class H(BaseHTTPRequestHandler):
    def log_message(self,*a): pass
    def send_body(self,code,ctype,body):
        b=body.encode(); self.send_response(code)
        self.send_header("Content-Type",ctype); self.send_header("Content-Length",str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        if self.path=="/": self.send_body(200,"text/html; charset=utf-8",PAGINA)
        elif self.path=="/api/health": self.send_body(200,"application/json",json.dumps({"ok":True,"agente":"ara1202","porta":PORTA}))
        elif self.path=="/api/demo": self.send_body(200,"application/json",json.dumps(panel(DEMO)))
        else: self.send_body(404,"application/json",'{"error":"not found"}')
    def do_POST(self):
        if self.path!="/api/panel": return self.send_body(404,"application/json",'{"error":"not found"}')
        try:
            data=json.loads(self.rfile.read(int(self.headers.get("Content-Length",0))) or b"{}")
            self.send_body(200,"application/json",json.dumps(panel(data)))
        except Exception as e: self.send_body(400,"application/json",json.dumps({"error":str(e)}))
def main(argv=None):
    args=[x for x in (argv or sys.argv[1:]) if not x.startswith("--lang")]
    cmd=args[0] if args else "demo"
    if cmd=="--version": print("ara1202 1.0.0")
    elif cmd=="demo": print(demo_text())
    elif cmd=="grafico":
        if len(args)>1: open(args[1],"w").write(grafico_svg())
        else: sys.stdout.write(grafico_svg())
    elif cmd=="panel":
        d=panel(json.load(open(args[1])))
        print(json.dumps(d,indent=2) if "--json" in sys.argv else
          f"Team {d['team']['attainmentPct']}% · Top {d['sellers'][0]['name']} · Projected {d['team']['projected']}")
    elif cmd=="serve":
        print(f"ARA 1202 at http://127.0.0.1:{PORTA}"); HTTPServer(("127.0.0.1",PORTA),H).serve_forever()
    else: print("usage: demo|panel <file> [--json]|grafico [path]|serve|--version",file=sys.stderr); return 2
    return 0
