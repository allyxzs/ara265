<p align="center"><img src="assets/demo.gif" alt="Demonstração do ARA 265" width="820"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo ARA 265" width="96"></p>

# ARA 265 · Culinária Compartilhada

> A vizinhança cozinha junta: cardápio, trocas e conta dividida sem planilha.

Agente local e privado para organizar receitas compartilhadas, trocas de ingredientes entre vizinhos e jantares coletivos: escala as porções, agrega a lista de compras, encontra trocas que se completam, alerta restrições alimentares e divide o custo por pessoa.

## O que faz

- **Cardápio coletivo**: pratos com responsável, tempo e ingredientes escalados para o nº de pessoas.
- **Lista de compras agregada**: soma o mesmo ingrediente entre pratos.
- **Trocas de ingredientes**: pares oferta↔procura que se completam.
- **Alertas de restrição**: cruza pratos com alergias/restrições declaradas.
- **Conta dividida**: custo total e por pessoa.

## Demonstração (saída real, determinística e offline)

```text
ARA 265 · Culinária Compartilhada — jantar coletivo p/ 8 pessoas (referência 2026-12-16)
  🍲 Moqueca de banana-da-terra — Marina (fictícia), 45 min
  🍲 Arroz de forno da vizinhança — Rui (fictício), 50 min
  🍲 Salada de feijão-fradinho — Lia (fictícia), 25 min
  🍲 Bolo de laranja coletivo — Tomás (fictício), 40 min
  lista de compras: 13 itens agregados e escalados
    · arroz (g): 800
    · banana-da-terra (un): 8
    · cebola roxa (un): 2
    · coentro (maço): 2
    · ervilha (g): 266.67
    · farinha (g): 400
    · feijão-fradinho (g): 1000
    · laranja (un): 4
    · leite de coco (ml): 800
    · ovos (un): 4
    · pimentão (un): 4
    · queijo coalho (g): 400
    · tomate (un): 6
  trocas de ingredientes que se completam: 2
    ↔ Marina (fictícia) e Rui (fictício): coentro ↔ limão
    ↔ Lia (fictícia) e Tomás (fictício): manjericão ↔ hortelã
  alertas de alergia/restrição: 2
    ⚠ Ana (fictícia) × Arroz de forno da vizinhança: queijo coalho (g)
    ⚠ Beto (fictício) × Bolo de laranja coletivo: ovos (un)
  custo total R$ 208.00 · por pessoa R$ 26.00 · tempo de cozinha 160 min
  observação (mascarada): jantar de sábado no salão; token: ••••
```

<p align="center"><img src="assets/print.png" alt="Interface do ARA 265" width="820"></p>

<p align="center"><img src="assets/grafico.svg" alt="Gráfico gerado pelo ARA 265" width="720"></p>

## Como rodar

```bash
./bin/ara265 demo        # demonstração offline com dados fictícios
./bin/ara265 serve       # interface em http://127.0.0.1:2650
make test                  # testes
make check                 # testes + gráfico byte a byte + exemplo
```

## API local (só 127.0.0.1:2650)

- `GET /api/health` → `{"ok":true,"agente":"ara265","porta":2650}`
- `GET /api/demo` → plano do jantar de demonstração
- `POST /api/planejar` → corpo JSON como `exemplo/cardapio.json`
- CLI: `./bin/ara265 planejar exemplo/cardapio.json`

## Privacidade

Local e privado: roda só na sua máquina, sem rede externa, sem CDN, sem
telemetria e sem dependências além da biblioteca padrão. Comunicação externa
só aconteceria com endereço/credencial que você mesmo indicar — por padrão
tudo é simulação local determinística, e segredos que aparecerem na entrada
são mascarados na saída, nunca ecoados por inteiro.

> Ressalva: alertas de restrição dependem do que for declarado na entrada; confira sempre os ingredientes com quem cozinha em caso de alergia.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
