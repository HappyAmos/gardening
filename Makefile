.PHONY: check lint test audit

check: lint test audit

lint:
	./scripts/check.sh lint

test:
	./scripts/check.sh test

audit:
	./scripts/check.sh audit
