#!/usr/bin/env bash
set -euo pipefail

poetry run rootlens \
  analyze \
  --logs data/sample/logs.jsonl \
  --metrics data/sample/metrics.jsonl
