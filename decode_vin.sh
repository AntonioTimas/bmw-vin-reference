#!/usr/bin/env bash
set -euo pipefail
VIN="${1:-WBACV61030LK07915}"
curl -fsS "https://airbmw.ru/api/vin/decode?vin=${VIN}" | python3 -m json.tool
