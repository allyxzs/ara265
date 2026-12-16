"""Página web — cardápio coletivo marrom/preto com laranja neon."""
from .core import planejar, DEMO_DADOS
def pagina():
    r=planejar(DEMO_DADOS)
    pratos="".join(f'<article class="prato"><span class="tempo">{p["tempo_min"]} min</span><h3>{p["nome"]}</h3><p>{p["responsavel"]}</p><ul>'
      +"".join(f"<li>{k}: {v:g}</li>" for k,v in p["ingredientes_escalados"].items())+"</ul></article>" for p in r["cardapio"])
    trocas="".join(f'<span class="chip">↔ {t["troca"]}</span>' for t in r["trocas"])
    compras="".join(f"<li>{k} <b>{v:g}</b></li>" for k,v in r["lista_compras"].items())
    alertas="".join(f'<li>⚠ {a["pessoa"]} × {a["prato"]}</li>' for a in r["alertas_alergia"])
    return f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>ARA 265 · Culinária Compartilhada</title>
<style>
*{{box-sizing:border-box}}body{{margin:0;font-family:system-ui,sans-serif;color:#fff3e6;
background:radial-gradient(900px 500px at 85% -10%,#5a2b08,transparent),linear-gradient(160deg,#170d06,#241207 60%,#120a05)}}
header{{padding:34px 5vw 8px;display:flex;gap:18px;align-items:center;flex-wrap:wrap}}
.logo{{width:64px;height:64px;border-radius:20px;background:linear-gradient(135deg,#ff7a1a,#ffb37a);display:grid;place-items:center;font-size:32px;color:#2a1200;font-weight:800}}
h1{{margin:0;font-size:clamp(28px,4vw,44px)}}.sub{{color:#d8b48f;margin:4px 0 0}}
nav{{padding:16px 5vw;display:flex;gap:10px;flex-wrap:wrap}}
nav span{{padding:9px 18px;border-radius:999px;border:1px solid #ffffff2b;background:#ffffff10;backdrop-filter:blur(8px)}}
nav span.on{{background:#ff7a1a;color:#2a1200;font-weight:700;border-color:transparent}}
.numeros{{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:16px;padding:8px 5vw}}
.num{{background:#ffffff0d;border:1px solid #ffffff22;border-radius:24px;padding:20px;backdrop-filter:blur(10px)}}
.num b{{font-size:46px;color:#ff9a3d;display:block}}.num span{{color:#d8b48f}}
main{{display:grid;grid-template-columns:2fr 1fr;gap:18px;padding:20px 5vw 40px}}@media(max-width:860px){{main{{grid-template-columns:1fr}}}}
.cardapio{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}}
.prato{{background:linear-gradient(165deg,#ffffff14,#ffffff06);border:1px solid #ff7a1a44;border-radius:26px;padding:20px;position:relative}}
.prato h3{{margin:6px 0 2px;font-size:20px}}.prato p{{color:#d8b48f;margin:0 0 10px}}
.prato ul{{margin:0;padding-left:18px;color:#f5e6d3;line-height:1.55}}
.tempo{{position:absolute;top:16px;right:16px;background:#ff7a1a;color:#2a1200;font-weight:800;border-radius:999px;padding:4px 12px}}
.painel{{background:#ffffff0d;border:1px solid #ffffff22;border-radius:26px;padding:22px;margin-bottom:16px}}
.painel h2{{margin-top:0}}.painel ul{{line-height:1.7;padding-left:18px}}
.chip{{display:inline-block;margin:4px;padding:8px 14px;border-radius:999px;background:#ff7a1a22;border:1px solid #ff7a1a88;color:#ffb37a}}
button{{background:#ff7a1a;border:0;color:#2a1200;font-weight:800;font-size:17px;padding:14px 24px;border-radius:999px;cursor:pointer}}
pre{{white-space:pre-wrap;color:#ffd9b3}}
</style></head><body>
<header><div class="logo">265</div><div><h1>Culinária Compartilhada</h1>
<p class="sub">Receitas, trocas de ingredientes e jantares coletivos — tudo local, na sua máquina.</p></div></header>
<nav><span class="on">Cardápio coletivo</span><span>Trocas</span><span>Lista de compras</span><span>Restrições</span></nav>
<section class="numeros">
<div class="num"><b>{r['participantes']}</b><span>pessoas no jantar</span></div>
<div class="num"><b>{len(r['cardapio'])}</b><span>pratos no cardápio</span></div>
<div class="num"><b>R$ {r['custo_por_pessoa']:.2f}</b><span>por pessoa</span></div>
<div class="num"><b>{len(r['trocas'])}</b><span>trocas combinadas</span></div></section>
<main><section><h2>Cardápio coletivo (escalado)</h2><div class="cardapio">{pratos}</div></section>
<aside><div class="painel"><h2>Trocas de ingredientes</h2>{trocas}</div>
<div class="painel"><h2>Lista de compras agregada</h2><ul>{compras}</ul></div>
<div class="painel"><h2>Alertas de restrição</h2><ul>{alertas}</ul>
<button onclick="rodar()">Recalcular pela API local</button><pre id="saida"></pre></div></aside></main>
<script>
async function rodar(){{const r=await fetch('/api/demo');const j=await r.json();
document.getElementById('saida').textContent='custo/pessoa R$ '+j.custo_por_pessoa+' · '+j.lista_compras_itens+' itens na lista';}}
</script></body></html>"""
