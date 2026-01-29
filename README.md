Minikube – Local Kubernetes Development

Minikube is a local Kubernetes tool focused on helping developers start, learn, and develop applications on Kubernetes using a local cluster.

Kubernetes Resource Short Names

Kubernetes provides built-in short aliases for commonly used resources.

Short Name	Resource
po	Pods
svc	Services
deploy	Deployments
rs	ReplicaSets
cm	ConfigMaps
ns	Namespaces

Example:

kubectl get po
kubectl get svc

What Is a Pod?

A Pod is the smallest deployable unit in Kubernetes.

Pod characteristics:

A Pod contains one or more containers

Containers inside a Pod:

Share the same network (IP, ports)

Share volumes

All containers in a Pod start, run, and terminate together

Pod Example
Pod
 ├── Flask container
 └── Sidecar container (logging / metrics)

Important Rule

Containers are never deployed directly in Kubernetes.
Kubernetes always runs containers inside Pods.

How Pods Are Created

In real-world Kubernetes usage:

❌ Pods are not created directly

✅ Pods are created and managed by controllers

Controllers handle:

Scaling

Self-healing

Restarts

Rolling updates

Controllers That Create Pods

The following Kubernetes resources create and manage Pods:

Deployment

Use case: Stateless applications (Flask, REST APIs)

ReplicaSet

Backend mechanism used by Deployments

StatefulSet

Use case: Databases (MySQL, PostgreSQL, Kafka)

DaemonSet

Use case: One Pod per node (logging, monitoring agents)

Job / CronJob

Use case: Batch jobs and scheduled tasks

Why Does kubectl get po -A Show Many Pods?

Kubernetes runs system Pods in addition to application Pods.

Using:

kubectl get po -A


lists Pods from all namespaces, including system components.

Common System Namespaces
Namespace	Purpose
kube-system	Core Kubernetes components
kube-proxy	Networking
coredns	DNS resolution
etcd	Cluster state storage
Key Takeaway
You define controllers (Deployment, StatefulSet, Job)
            ↓
Controllers create and manage Pods
            ↓
Pods run containers

| Namespace         | Purpose                                |
| ----------------- | -------------------------------------- |
| `default`         | Default namespace if none is specified |
| `demo`            | Your newly created namespace           |
| `kube-system`     | Core Kubernetes system components      |
| `kube-public`     | Publicly readable data (rarely used)   |
| `kube-node-lease` | Node heartbeat and lease info          |
