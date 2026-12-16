import json, os, sys, threading, unittest, urllib.request
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from culinaria_compartilhada.core import escalar, lista_compras, trocas_possiveis, alertas_alergia, planejar, demo, grafico_svg, mascarar, DEMO_DADOS
from culinaria_compartilhada.server import Handler
from http.server import ThreadingHTTPServer
class Nucleo(unittest.TestCase):
    def test_escalar(self): self.assertEqual(escalar({"arroz (g)":300},3,6),{"arroz (g)":600.0})
    def test_escalar_invalido(self): self.assertRaises(ValueError,escalar,{"a":1},0,2)
    def test_lista_agrega(self):
        pratos=[{"nome":"a","porcoes_base":2,"ingredientes":{"ovos (un)":2}},
                {"nome":"b","porcoes_base":4,"ingredientes":{"ovos (un)":4}}]
        self.assertEqual(lista_compras(pratos,4)["ovos (un)"],8.0)
    def test_trocas(self):
        t=trocas_possiveis(DEMO_DADOS["trocas"]); self.assertEqual(len(t),2)
    def test_alergia(self):
        a=alertas_alergia(DEMO_DADOS["pratos"],DEMO_DADOS["restricoes"]); self.assertEqual(len(a),2)
    def test_planejar_custo(self):
        r=planejar(DEMO_DADOS); self.assertEqual(r["custo_por_pessoa"],round(r["custo_total"]/8,2))
    def test_mascara(self):
        self.assertNotIn("segredo-que-nao-deve-vazar",demo()); self.assertIn("••••",mascarar("token: abc"))
    def test_demo_deterministica(self): self.assertEqual(demo(),demo())
    def test_grafico_deterministico(self):
        self.assertEqual(grafico_svg(),grafico_svg()); self.assertIn("Moqueca",grafico_svg())
    def test_planejar_invalido(self): self.assertRaises(ValueError,planejar,{"participantes":0,"pratos":[]})
class Servidor(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.srv=ThreadingHTTPServer(("127.0.0.1",0),Handler); cls.porta=cls.srv.server_address[1]
        threading.Thread(target=cls.srv.serve_forever,daemon=True).start()
    @classmethod
    def tearDownClass(cls): cls.srv.shutdown()
    def get(self,p): return urllib.request.urlopen(f"http://127.0.0.1:{self.porta}{p}",timeout=5).read().decode()
    def test_health(self):
        j=json.loads(self.get("/api/health")); self.assertEqual(j,{"ok":True,"agente":"ara265","porta":2650})
    def test_demo_api(self): self.assertEqual(json.loads(self.get("/api/demo"))["participantes"],8)
    def test_pagina(self): self.assertIn("Culinária Compartilhada",self.get("/"))
    def test_post(self):
        req=urllib.request.Request(f"http://127.0.0.1:{self.porta}/api/planejar",
            data=json.dumps(DEMO_DADOS).encode(),headers={"Content-Type":"application/json"})
        j=json.loads(urllib.request.urlopen(req,timeout=5).read()); self.assertEqual(len(j["trocas"]),2)
if __name__=="__main__": unittest.main()
