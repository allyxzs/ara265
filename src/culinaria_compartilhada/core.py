"""Núcleo do ARA 265 · Culinária Compartilhada (local/privado, só stdlib)."""
import json, re
VERSAO="1.0.0"; PORTA=2650
SEGREDO=re.compile(r"(?i)(token|senha|secret|api[_-]?key)\s*[:=]\s*\S+")
def mascarar(texto):
    return SEGREDO.sub(lambda m: m.group(1)+": ••••", str(texto))

def escalar(ingredientes, porcoes_base, porcoes_alvo):
    if porcoes_base<=0 or porcoes_alvo<=0: raise ValueError("porções devem ser positivas")
    f=porcoes_alvo/porcoes_base
    return {k: round(float(v)*f,2) for k,v in sorted(ingredientes.items())}

def lista_compras(pratos, participantes):
    """Agrega ingredientes de todos os pratos escalados p/ os participantes."""
    total={}
    for p in pratos:
        for item,qtd in escalar(p["ingredientes"],p["porcoes_base"],participantes).items():
            total[item]=round(total.get(item,0)+qtd,2)
    return dict(sorted(total.items()))

def trocas_possiveis(ofertas):
    """ofertas: [{pessoa, oferece, procura}] -> pares que se completam."""
    pares=[]
    for i,a in enumerate(ofertas):
        for b in ofertas[i+1:]:
            if a["oferece"].lower()==b["procura"].lower() and b["oferece"].lower()==a["procura"].lower():
                pares.append({"entre":[a["pessoa"],b["pessoa"]],
                              "troca":f'{a["oferece"]} ↔ {b["oferece"]}'})
    return pares

def alertas_alergia(pratos, restricoes):
    """restricoes: {pessoa:[ingrediente,...]} -> alertas por prato."""
    alertas=[]
    for p in pratos:
        ings={i.lower() for i in p["ingredientes"]}
        for pessoa,proibidos in sorted(restricoes.items()):
            choque=sorted(ings & {x.lower() for x in proibidos})
            if choque: alertas.append({"pessoa":pessoa,"prato":p["nome"],"ingredientes":choque})
    return alertas

def planejar(dados):
    participantes=int(dados.get("participantes",0))
    if participantes<=0: raise ValueError("participantes deve ser positivo")
    pratos=dados.get("pratos",[])
    if not pratos: raise ValueError("informe ao menos um prato")
    custo_total=round(sum(float(p.get("custo_base",0))*participantes/p["porcoes_base"] for p in pratos),2)
    tempo_total=sum(int(p.get("tempo_min",0)) for p in pratos)
    return {
      "participantes":participantes,
      "cardapio":[{"nome":p["nome"],"responsavel":p.get("responsavel","a definir"),
                   "tempo_min":int(p.get("tempo_min",0)),
                   "ingredientes_escalados":escalar(p["ingredientes"],p["porcoes_base"],participantes)}
                  for p in pratos],
      "lista_compras":lista_compras(pratos,participantes),
      "trocas":trocas_possiveis(dados.get("trocas",[])),
      "alertas_alergia":alertas_alergia(pratos,dados.get("restricoes",{})),
      "custo_total":custo_total,
      "custo_por_pessoa":round(custo_total/participantes,2),
      "tempo_total_min":tempo_total,
      "observacao":mascarar(dados.get("observacao","")),
    }

DEMO_DADOS={
 "participantes":8,
 "pratos":[
  {"nome":"Moqueca de banana-da-terra","responsavel":"Marina (fictícia)","porcoes_base":4,"tempo_min":45,"custo_base":48.0,
   "ingredientes":{"banana-da-terra (un)":4,"leite de coco (ml)":400,"pimentão (un)":2,"coentro (maço)":1}},
  {"nome":"Arroz de forno da vizinhança","responsavel":"Rui (fictício)","porcoes_base":6,"tempo_min":50,"custo_base":36.0,
   "ingredientes":{"arroz (g)":600,"queijo coalho (g)":300,"ervilha (g)":200}},
  {"nome":"Salada de feijão-fradinho","responsavel":"Lia (fictícia)","porcoes_base":4,"tempo_min":25,"custo_base":20.0,
   "ingredientes":{"feijão-fradinho (g)":500,"tomate (un)":3,"cebola roxa (un)":1}},
  {"nome":"Bolo de laranja coletivo","responsavel":"Tomás (fictício)","porcoes_base":8,"tempo_min":40,"custo_base":24.0,
   "ingredientes":{"farinha (g)":400,"laranja (un)":4,"ovos (un)":4}}],
 "trocas":[
  {"pessoa":"Marina (fictícia)","oferece":"coentro","procura":"limão"},
  {"pessoa":"Rui (fictício)","oferece":"limão","procura":"coentro"},
  {"pessoa":"Lia (fictícia)","oferece":"manjericão","procura":"hortelã"},
  {"pessoa":"Tomás (fictício)","oferece":"hortelã","procura":"manjericão"}],
 "restricoes":{"Ana (fictícia)":["queijo coalho (g)"],"Beto (fictício)":["ovos (un)"]},
 "observacao":"jantar de sábado no salão; token: segredo-que-nao-deve-vazar",
}
def demo():
    r=planejar(DEMO_DADOS)
    linhas=[f"ARA 265 · Culinária Compartilhada — jantar coletivo p/ {r['participantes']} pessoas (referência 2026-12-16)"]
    for p in r["cardapio"]:
        linhas.append(f"  🍲 {p['nome']} — {p['responsavel']}, {p['tempo_min']} min")
    linhas.append(f"  lista de compras: {len(r['lista_compras'])} itens agregados e escalados")
    for item,qtd in r["lista_compras"].items(): linhas.append(f"    · {item}: {qtd:g}")
    linhas.append(f"  trocas de ingredientes que se completam: {len(r['trocas'])}")
    for t in r["trocas"]: linhas.append(f"    ↔ {' e '.join(t['entre'])}: {t['troca']}")
    linhas.append(f"  alertas de alergia/restrição: {len(r['alertas_alergia'])}")
    for a in r["alertas_alergia"]: linhas.append(f"    ⚠ {a['pessoa']} × {a['prato']}: {', '.join(a['ingredientes'])}")
    linhas.append(f"  custo total R$ {r['custo_total']:.2f} · por pessoa R$ {r['custo_por_pessoa']:.2f} · tempo de cozinha {r['tempo_total_min']} min")
    linhas.append(f"  observação (mascarada): {r['observacao']}")
    return "\n".join(linhas)+"\n"

def grafico_svg():
    r=planejar(DEMO_DADOS); pratos=r["cardapio"]; mx=max(p["tempo_min"] for p in pratos)
    barras=""
    for i,p in enumerate(pratos):
        y=70+i*64; w=int(520*p["tempo_min"]/mx)
        barras+=(f'<text x="24" y="{y+18}" fill="#f5e6d3" font-size="15">{p["nome"]}</text>'
                 f'<rect x="24" y="{y+26}" width="{w}" height="18" rx="9" fill="#ff7a1a"/>'
                 f'<text x="{32+w}" y="{y+41}" fill="#ffb37a" font-size="14">{p["tempo_min"]} min</text>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 360">'
      '<rect width="720" height="360" fill="#170d06"/>'
      '<text x="24" y="42" fill="#fff3e6" font-size="22" font-weight="bold">Tempo de cozinha por prato — jantar coletivo (demo)</text>'
      +barras+"</svg>\n")
