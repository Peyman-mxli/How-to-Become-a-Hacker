# Container orchestration

Orchestrators schedule workloads, reconcile desired state, monitor health, scale replicas and coordinate updates. Kubernetes control plane includes API server, scheduler and controllers; kubelet manages Pods on nodes. A Pod is the smallest deployable unit; Deployment manages replicas; Service provides stable network access. Kubernetes is not exclusively Google Cloud and Docker Engine is not itself Kubernetes.

```mermaid
flowchart LR
 A[Desired state] --> B[API server]
 B --> C[Scheduler / controllers]
 C --> D[Node 1 / Pods]
 C --> E[Node 2 / Pods]
```

## Optional lab
Use only an existing disposable authorized cluster. Check kubectl config current-context, kubectl get nodes, kubectl get pods -A (read-only). Install a local cluster only if needed using official kind or minikube instructions; no purchase required. Example manifest for inspection:
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: htb18-demo
spec:
  replicas: 2
  selector:
    matchLabels:
      app: htb18-demo
  template:
    metadata:
      labels:
        app: htb18-demo
    spec:
      containers:
        - name: web
          image: nginx:alpine
```
replicas sets desired count; selector matches template labels; containers identifies image. No public port. Do not apply to production. If an approved disposable cluster and namespace exist, use kubectl apply -f deployment.yaml, kubectl get deployment htb18-demo, kubectl rollout status deployment/htb18-demo, then kubectl delete -f deployment.yaml, only after checking context and unique name. Expected two available replicas if image/network/resources permit. No execution verified.

## Swarm and Mesos
Docker Swarm groups managers and workers, schedules services and reconciles replicas. Vagrant provisions nodes; it is not a scheduler. Source historical Windows Swarm diagram includes Vagrant/VirtualBox host, registry and three Windows nodes. Do not assume compatibility today or initialize swarm on existing Desktop for this lesson. Apache Mesos historically allocated cluster resources to frameworks; Apache Attic lists retirement, so it is a historical topic rather than a new installation recommendation. Compose commonly manages services on one engine.
References: https://kubernetes.io/docs/concepts/ ; https://docs.docker.com/engine/swarm/ ; https://attic.apache.org/projects/mesos.html
