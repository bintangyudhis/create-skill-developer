# Fixture Latihan

Kode di folder ini sengaja rentan dan secret di sini PALSU, dibuat untuk latihan scan.

## Isi

- `app.py`: fungsi `get_user_unsafe` memakai query yang dirangkai dari string, dan `get_user_safe` memakai query berparameter. Semgrep menemukan 1 temuan pada fungsi yang tidak aman.
- `secret.py`: token GitHub palsu untuk latihan gitleaks. Token ini tidak asli dan tidak bisa dipakai untuk apa pun.
- `requirements.txt`: Django 2.2 dan requests 2.25.1 yang sudah lama, untuk latihan scan dependensi. Trivy menemukan 47 kerentanan, pip-audit menemukan kerentanan pada requests dan dependensi transitifnya.

## Cara memakai

```bash
semgrep --config auto app.py
gitleaks detect --source . --no-git -v
pip-audit -r requirements.txt
trivy fs --scanners vuln .
```

Jangan pernah menaruh secret asli di folder contoh seperti ini.
