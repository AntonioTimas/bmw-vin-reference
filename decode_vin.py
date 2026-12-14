#!/usr/bin/env python3
"""Minimal example calling the free public BMWAIR VIN decoder API."""

from __future__ import annotations

import json
import sys
import urllib.parse
import urllib.request


def decode_vin(vin: str) -> dict[str, object]:
    url = f"https://airbmw.ru/api/vin/decode?vin={urllib.parse.quote(vin.strip().upper())}"
    req = urllib.request.Request(url, headers={"User-Agent": "bmw-vin-reference/1.0"})
    with urllib.request.urlopen(req, timeout=10) as resp:
        return json.loads(resp.read().decode("utf-8"))


if __name__ == "__main__":
    sample_vin = sys.argv[1] if len(sys.argv) > 1 else "WBACV61030LK07915"
    print(json.dumps(decode_vin(sample_vin), ensure_ascii=False, indent=2))
