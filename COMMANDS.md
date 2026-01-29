## Cluster Info
kubectl cluster-info
output: Kubernetes control plane is running at https://127.0.0.1:58942
CoreDNS is running at https://127.0.0.1:58942/api/v1/namespaces/kube-system/services/kube-dns:dns/proxy

kubectl get nodes
PS C:\Users\manic\projects\kubernetes-command-playground> kubectl get nodes
NAME       STATUS   ROLES           AGE   VERSION
minikube   Ready    control-plane   16m   v1.34.0

## Namespace
kubectl get ns
PS C:\Users\manic\projects\kubernetes-command-playground> kubectl get ns
NAME              STATUS   AGE
default           Active   16m
kube-node-lease   Active   16m
kube-public       Active   16m
kube-system       Active   16m

kubectl create ns demo

PS C:\Users\manic\projects\kubernetes-command-playground> kubectl create ns demo
namespace/demo created
PS C:\Users\manic\projects\kubernetes-command-playground> kubectl get ns        
NAME              STATUS   AGE
default           Active   17m
demo              Active   7s
kube-node-lease   Active   17m
kube-public       Active   17m

kubectl config set-context --current --namespace=demo

## Apply Resources
kubectl apply -f k8s/
kubectl get all

## Pods
kubectl get pods
kubectl describe pod <pod>
kubectl logs <pod>
kubectl exec -it <pod> -- /bin/sh

## Services
kubectl get svc
kubectl describe svc flask-service

## ConfigMaps & Secrets
kubectl get cm
kubectl describe cm app-config
kubectl get secrets

## Scaling
kubectl scale deployment flask-app --replicas=4

## Rollouts
kubectl rollout status deployment flask-app
kubectl rollout history deployment flask-app
kubectl rollout undo deployment flask-app

## Debugging
kubectl describe pod <pod>
kubectl get events --sort-by=.metadata.creationTimestamp

## Cleanup
kubectl delete ns demo
