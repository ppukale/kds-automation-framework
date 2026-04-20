#!/bin/bash
set -e

PIPELINE_URL="${CI_PIPELINE_URL:-}"
TOKEN="${CI_TRIGGER_TOKEN:-}"
REF="${CI_REF:-main}"
MARKERS="${1:-smoke}"

if [ -z "${PIPELINE_URL}" ] || [ -z "${TOKEN}" ]; then
  echo "Error: CI_PIPELINE_URL and CI_TRIGGER_TOKEN must be set"
  exit 1
fi

echo "Triggering CI pipeline for ref: ${REF}, markers: ${MARKERS}"
curl -X POST \
  "${PIPELINE_URL}" \
  -F "token=${TOKEN}" \
  -F "ref=${REF}" \
  -F "variables[MARKERS]=${MARKERS}"
