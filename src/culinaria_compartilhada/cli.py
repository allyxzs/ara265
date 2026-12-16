"""CLI do ARA 265."""
import json, sys
from .core import demo, grafico_svg, planejar, VERSAO
from .server import serve
def main(argv=None):
    argv=list(sys.argv[1:] if argv is None else argv)
    cmd=argv[0] if argv else "demo"
    if cmd=="demo": print(demo(),end="")
    elif cmd=="planejar":
        dados=json.load(open(argv[1],encoding="utf-8")) if len(argv)>1 else {}
        print(json.dumps(planejar(dados),ensure_ascii=False,indent=2))
    elif cmd=="grafico":
        svg=grafico_svg()
        if len(argv)>1: open(argv[1],"w",encoding="utf-8").write(svg)
        else: print(svg,end="")
    elif cmd=="serve": serve(int(argv[1]) if len(argv)>1 else 2650)
    elif cmd in ("--version","-V"): print(f"ara265 {VERSAO}")
    else: print("uso: ara265 [demo|planejar arquivo.json|grafico [saida.svg]|serve [porta]|--version]"); return 2
    return 0
if __name__=="__main__": raise SystemExit(main())
