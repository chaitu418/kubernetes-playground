# Debugging Kubernetes Issues

## Pod CrashLoopBackOff
kubectl logs <pod>
kubectl describe pod <pod>

## ImagePullBackOff
Check image name and registry access

## Service Not Accessible
kubectl describe svc
kubectl get endpoints
