"""Pemeriksa contoh dan aturan tulisan repo ai-devops.

Memeriksa: tanpa em dash dan en dash dan tanpa emoji di berkas Markdown,
Dockerfile multi-stage dengan HEALTHCHECK dan USER, compose dan konfigurasi
Prometheus yang valid YAML, manifest Kubernetes yang valid YAML, template
pipeline yang memuat empat job, dan konfigurasi Terraform minimal.
Keluar 0 bila semua lolos, 1 bila ada yang gagal.
"""
import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]
failures = []
passed = 0


def check(name, ok, detail=""):
    global passed
    if ok:
        passed += 1
        print(f"OK {name}")
    else:
        failures.append(name)
        print(f"GAGAL {name} {detail}")


def load_yaml(path):
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_yaml_all(path):
    with open(path, encoding="utf-8") as f:
        return [d for d in yaml.safe_load_all(f) if d is not None]


md_files = sorted(ROOT.rglob("*.md"))
check("berkas markdown ditemukan", len(md_files) >= 10, f"hanya {len(md_files)}")
for path in md_files:
    text = path.read_text(encoding="utf-8")
    rel = str(path.relative_to(ROOT))
    check(f"tanpa em dash {rel}", "\u2014" not in text)
    check(f"tanpa en dash {rel}", "\u2013" not in text)
    check(f"tanpa emoji {rel}", not re.search(r"[\U0001F000-\U0001FAFF\u2600-\u27BF]", text))

dockerfile = (ROOT / "examples/demo-app/Dockerfile").read_text(encoding="utf-8")
check("Dockerfile multi-stage", dockerfile.count("FROM ") == 2)
check("Dockerfile HEALTHCHECK", "HEALTHCHECK" in dockerfile)
check("Dockerfile USER non-root", "USER node" in dockerfile)
check("Dockerfile tanpa latest", ":latest" not in dockerfile)

compose = load_yaml(ROOT / "examples/demo-app/compose.yaml")
check("compose valid YAML", isinstance(compose, dict))
check("compose punya healthcheck", "healthcheck" in compose["services"]["app"])

prom = load_yaml(ROOT / "examples/monitoring/prometheus.yml")
check("prometheus valid YAML", "scrape_configs" in prom)
check("prometheus scrape demo-app", any(j["job_name"] == "demo-app" for j in prom["scrape_configs"]))

alerts = load_yaml(ROOT / "examples/monitoring/alert-rules.yml")
check("alert rules valid YAML", "groups" in alerts)
check("alert ServiceDown ada", any(r["alert"] == "ServiceDown" for g in alerts["groups"] for r in g["rules"]))

mon_compose = load_yaml(ROOT / "examples/monitoring/compose.monitoring.yaml")
check("compose monitoring valid YAML", "prometheus" in mon_compose["services"] and "grafana" in mon_compose["services"])

ci = (ROOT / "templates/ci-pipeline.md").read_text(encoding="utf-8")
for job in ("test:", "build:", "scan:", "deploy:"):
    check(f"template pipeline punya job {job}", job in ci)

tf = (ROOT / "examples/terraform-minimal/main.tf").read_text(encoding="utf-8")
check("terraform required_version", "required_version" in tf)
check("terraform tanpa provider cloud", "provider " not in tf)
check("terraform punya output", tf.count("output ") >= 2)

server = (ROOT / "examples/demo-app/server.js").read_text(encoding="utf-8")
check("server punya endpoint health", '"/health"' in server)
check("server punya endpoint metrics", '"/metrics"' in server)

k8s_text = (ROOT / "templates/deployment-manifests.md").read_text(encoding="utf-8")
blocks = re.findall(r"```yaml\n(.*?)```", k8s_text, re.S)
k8s_ok = False
for block in blocks:
    try:
        docs = [d for d in yaml.safe_load_all(block) if d is not None]
        if any(d.get("kind") == "Deployment" for d in docs):
            k8s_ok = True
    except yaml.YAMLError:
        pass
check("manifest Kubernetes valid YAML", k8s_ok)

print(f"\n{passed} pemeriksaan lolos, {len(failures)} gagal")
if failures:
    print("Gagal: " + ", ".join(failures))
    sys.exit(1)
