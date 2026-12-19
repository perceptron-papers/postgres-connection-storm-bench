VENV := .venv
PY := $(VENV)/bin/python

.PHONY: verify clean
verify: $(PY)
	$(PY) scripts/verify.py

$(PY): requirements.txt
	python3 -m venv $(VENV)
	$(VENV)/bin/pip install -q -r requirements.txt
	touch $(PY)

clean:
	rm -rf $(VENV)
