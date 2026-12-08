PYTHON ?= python3
PREFIX ?= $(HOME)/.global

.PHONY: build check install develop uninstall dist clean
build:
	"$(PYTHON)" -m compileall -q src

check: build
	"$(PYTHON)" bin/yhwh-baal --doctor

install develop uninstall:
	"$(PYTHON)" tools/install.py "$@" "$(PREFIX)"

dist:
	"$(PYTHON)" -m build

clean:
	rm -rf build dist
