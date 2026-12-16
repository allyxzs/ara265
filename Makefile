.PHONY: build test demo grafico serve assets check clean

build:
	./bin/ara265 --version

test:
	python3 -m unittest discover -s tests -v

demo:
	./bin/ara265 demo

grafico:
	./bin/ara265 grafico assets/grafico.svg

serve:
	./bin/ara265 serve

assets:
	python3 tools/make_assets.py

check: test
	./bin/ara265 grafico /tmp/ara265-grafico-check.svg
	diff assets/grafico.svg /tmp/ara265-grafico-check.svg
	./bin/ara265 demo > /dev/null
	./bin/ara265 planejar exemplo/cardapio.json > /dev/null

clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
