
# Kubernetes Fundamentals

## 1. What Is Kubernetes?

Kubernetes is an open-source container orchestration platform. It automates the deployment, scaling, and management of containerized applications across a cluster of machines.

A Kubernetes cluster consists of a control plane and worker nodes.

## 2. Cluster Architecture

The control plane manages the cluster's desired state.

Key components:

- API Server: exposes the Kubernetes API and handles requests.
- Scheduler: assigns newly created Pods to suitable nodes.
- Controller Manager: runs controllers that monitor cluster state and make corrections.
- etcd: stores Kubernetes cluster data.

Worker node components:

- Kubelet: ensures containers described by Pod specifications are running.
- Container Runtime: runs containers.
- Kube-proxy: implements network rules that support Kubernetes Services.

## 3. Pods

A Pod is the smallest deployable unit in Kubernetes.

A Pod can contain one or more containers that share network resources and may share storage volumes.

Pods are generally managed through higher-level controllers rather than created manually for production workloads.

## 4. Deployments

A Deployment manages a set of replicated Pods.

It supports:

- Declarative application updates.
- Scaling the number of replicas.
- Rolling updates.
- Rollbacks to previous revisions.

Example:

`kubectl create deployment nginx --image=nginx`

Scale the Deployment:

`kubectl scale deployment nginx --replicas=3`

## 5. Services

A Service provides a stable network endpoint for accessing a group of Pods.

Common Service types:

- ClusterIP: exposes the Service inside the cluster. This is the default type.
- NodePort: exposes the Service on a port on each node.
- LoadBalancer: provisions or integrates with an external load balancer when supported by the environment.

Services use label selectors to identify the Pods that receive traffic.

## 6. ConfigMaps and Secrets

ConfigMaps store non-confidential configuration data separately from container images.

Secrets store sensitive data such as credentials and tokens.

Both can provide configuration to Pods through environment variables or mounted files.

Kubernetes Secrets are not automatically encrypted in etcd by default. Appropriate encryption and access controls must be configured.

## 7. Namespaces

Namespaces provide logical separation of resources within a cluster.

They are useful for separating environments, teams, or applications.

Namespaces do not provide a complete security boundary by themselves. Additional access controls and policies may be required.

## 8. Common kubectl Commands

- `kubectl get pods`: lists Pods.
- `kubectl get nodes`: lists cluster nodes.
- `kubectl get deployments`: lists Deployments.
- `kubectl describe pod <name>`: displays detailed Pod information.
- `kubectl logs <pod-name>`: displays container logs.
- `kubectl apply -f deployment.yaml`: applies a configuration file.
- `kubectl delete -f deployment.yaml`: deletes resources defined in a file.

## Sources

- https://kubernetes.io/docs/concepts/overview/
- https://kubernetes.io/docs/concepts/architecture/
- https://kubernetes.io/docs/concepts/workloads/pods/
- https://kubernetes.io/docs/concepts/workloads/controllers/deployment/
- https://kubernetes.io/docs/concepts/services-networking/service/
- https://kubernetes.io/docs/concepts/configuration/

Document type: Curated technical notes
Topic: Kubernetes fundamentals
