# Core Kubernetes Commands

## Viewing Resources
kubectl get pods
kubectl get svc
kubectl get deployments

## Inspecting
kubectl describe pod <pod>
kubectl logs <pod>

## Accessing Containers
kubectl exec -it <pod> -- /bin/sh
