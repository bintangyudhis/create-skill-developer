# Template Manifest Deploy Kubernetes

Salin manifest ke repo Kubernetes-mu dan ganti nama image, jumlah replika, dan namespace dengan milikmu. Health check memakai endpoint `/health` dari aplikasi demo di repo ini.

## Rolling deploy

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: demo-app
spec:
  replicas: 3
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxUnavailable: 1
      maxSurge: 1
  selector:
    matchLabels:
      app: demo-app
  template:
    metadata:
      labels:
        app: demo-app
    spec:
      containers:
        - name: app
          image: demo-app:1.0
          ports:
            - containerPort: 3000
          livenessProbe:
            httpGet:
              path: /health
              port: 3000
            initialDelaySeconds: 5
            periodSeconds: 10
          readinessProbe:
            httpGet:
              path: /health
              port: 3000
            initialDelaySeconds: 5
            periodSeconds: 5
---
apiVersion: v1
kind: Service
metadata:
  name: demo-app
spec:
  selector:
    app: demo-app
  ports:
    - port: 80
      targetPort: 3000
```

Perintah deploy dan rollback:

```bash
kubectl apply -f deployment.yaml
kubectl rollout status deployment/demo-app
kubectl rollout undo deployment/demo-app
```

## Blue-green deploy

Dua Deployment, `demo-app-blue` dan `demo-app-green`, dengan label `version: blue` dan `version: green`. Service menunjuk ke satu warna lewat selector:

```yaml
apiVersion: v1
kind: Service
metadata:
  name: demo-app
spec:
  selector:
    app: demo-app
    version: blue
  ports:
    - port: 80
      targetPort: 3000
```

Pindah traffic dengan mengubah `version: blue` menjadi `version: green` di Service, lalu apply. Rollback dengan mengembalikan selector ke `blue`.

## Canary deploy

Dua Deployment, `demo-app-stable` dengan 9 replika dan `demo-app-canary` dengan 1 replika, dengan label yang sama `app: demo-app` supaya Service membagi traffic secara proporsional. Kriteria sukses ditulis sebelum deploy:

- Error 5xx canary tidak lebih dari 1 persen selama 10 menit.
- Latensi p95 canary tidak naik lebih dari 20 persen dari stabil.

Bila kriteria gagal, hapus Deployment canary. Bila lolos, naikkan replika canary bertahap sampai 100 persen, lalu ganti image stabil dengan image canary.

## Status tes

Manifest di atas diperiksa strukturnya oleh skrip repo ini. Menjalankannya ke cluster nyata masih untested karena tidak ada cluster Kubernetes di VM ini. Lihat `TESTED.md`.
