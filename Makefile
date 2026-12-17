.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1202 demo
grafico:
	./bin/ara1202 grafico assets/grafico.svg
serve:
	./bin/ara1202 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1202 grafico /tmp/ara1202-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1202-grafico-check.svg
	./bin/ara1202 demo > /dev/null
	./bin/ara1202 panel exemplo/vendedores.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
