#!/usr/bin/env python3
"""Periksa struktur berkas OpenAPI: versi, jumlah endpoint, jumlah skema,
dan tiap operasi punya respons. Pemakaian:
  python3 validate-openapi.py <berkas.yaml>
"""

import sys

import yaml


def main():
    if len(sys.argv) != 2:
        print("pemakaian: validate-openapi.py <berkas.yaml>")
        return 2
    with open(sys.argv[1], encoding="utf-8") as f:
        spec = yaml.safe_load(f)
    errors = []
    if "openapi" not in spec:
        errors.append("field openapi tidak ada")
    if "paths" not in spec or not spec["paths"]:
        errors.append("paths kosong")
    endpoints = 0
    for path, item in (spec.get("paths") or {}).items():
        for method in ("get", "post", "put", "patch", "delete"):
            op = item.get(method)
            if op is None:
                continue
            endpoints += 1
            if "responses" not in op or not op["responses"]:
                errors.append(f"{method.upper()} {path} tidak punya responses")
            if method in ("post", "put", "patch") and "requestBody" not in op:
                errors.append(f"{method.upper()} {path} tidak punya requestBody")
    schemas = spec.get("components", {}).get("schemas", {})
    print(f"versi OpenAPI: {spec.get('openapi')}")
    print(f"endpoint: {endpoints}")
    print(f"skema: {len(schemas)}")
    print(f"kesalahan struktur: {len(errors)}")
    for error in errors:
        print("  - " + error)
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
