#!/bin/bash
set -e

MARKERS="${MARKERS:-smoke}"
ALLURE_DIR="reports/allure-results"

echo "Running KDS automation tests (markers: ${MARKERS})"

pytest tests/ \
  -m "${MARKERS}" \
  --alluredir="${ALLURE_DIR}" \
  --tb=short \
  -v \
  "$@"

echo "Generating Allure report..."
allure generate "${ALLURE_DIR}" --clean -o reports/allure-report

echo "Done. Open reports/allure-report/index.html to view results."
