#!/bin/sh
# Download the Death Penalty Information Center's execution database (CSV) into archive/.
set -e
cd "$(dirname "$0")/.."
ua="datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
curl -fsSL -A "$ua" https://deathpenaltyinfo.org/query/executions.csv -o archive/dpic-executions.csv
