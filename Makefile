install:
	python -m pip install -e .

test:
	python -m unittest discover -s tests -v

scan:
	python -m kubeguard_sentinel scan --input examples/sample_assets.json --output reports/latest.json

lint:
	ruff check .
