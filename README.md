# Todo App — Kubernetes / Minikube

Application de gestion de tâches déployée sur Kubernetes avec Minikube.

## Lancer le projet

```bash
minikube start

kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/configmap.yaml
kubectl apply -f k8s/secret.yaml
kubectl apply -f k8s/postgres-pvc.yaml
kubectl apply -f k8s/postgres-deployment.yaml
kubectl apply -f k8s/postgres-service.yaml
kubectl apply -f k8s/backend-deployment.yaml
kubectl apply -f k8s/backend-service.yaml
kubectl apply -f k8s/frontend-deployment.yaml
kubectl apply -f k8s/frontend-service.yaml
```

## Construire les images dans Minikube

```bash
minikube image build -t todo-frontend:1.0 ./frontend
minikube image build -t todo-backend:1.0 ./backend
```

## Accéder à l'application

```bash
kubectl port-forward -n todo-app service/frontend-service 8080:80
```

Ouvrir : http://localhost:8080

## Tester le backend

```bash
kubectl port-forward -n todo-app service/backend-service 5000:5000
curl http://localhost:5000/tasks
```

## Structure

```
todo-k8s-app/
├── frontend/
│   ├── Dockerfile
│   ├── index.html
│   └── app.js
├── backend/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── main.py
└── k8s/
    ├── namespace.yaml
    ├── configmap.yaml
    ├── secret.yaml
    ├── postgres-pvc.yaml
    ├── postgres-deployment.yaml
    ├── postgres-service.yaml
    ├── backend-deployment.yaml
    ├── backend-service.yaml
    ├── frontend-deployment.yaml
    └── frontend-service.yaml
```

## Rôle de chaque ressource Kubernetes

- **Namespace** : isole toutes les ressources du projet dans un espace nommé `todo-app`, évitant les conflits avec d'autres applications du cluster.
- **ConfigMap** : stocke la configuration non sensible (nom de la base, utilisateur, hôte, port) sous forme de variables d'environnement injectées dans les conteneurs.
- **Secret** : stocke le mot de passe PostgreSQL encodé en base64, séparé du code source et des fichiers de configuration lisibles.
- **PersistentVolumeClaim (PVC)** : réserve un espace de stockage persistant pour PostgreSQL afin que les données survivent aux redémarrages du pod.
- **Deployment** : définit comment déployer chaque service (image, ports, variables d'environnement, nombre de replicas). Un Deployment par service : postgres, backend, frontend.
- **Service** : expose chaque Deployment à l'intérieur du cluster via un nom DNS stable. PostgreSQL et le backend utilisent ClusterIP (accès interne uniquement), ce qui empêche toute exposition directe vers l'extérieur.

## Nettoyage

```bash
kubectl delete namespace todo-app
minikube stop
```
