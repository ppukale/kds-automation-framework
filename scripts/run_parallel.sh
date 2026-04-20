#!/bin/bash
set -e

WORKERS="${WORKERS:-3}"
ALLURE_DIR="reports/allure-results"

echo "Running KDS tests in parallel with ${WORKERS} workers"

pytest tests/ \
  -n "${WORKERS}" \
  --alluredir="${ALLURE_DIR}" \
  --tb=short \
  -v \
  "$@"

allure generate "${ALLURE_DIR}" --clean -o reports/allure-report
echo "Parallel run complete."
