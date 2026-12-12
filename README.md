# secure-ai-kubernetes-lab
## Project Status

| Phase | Objective | Status |
|---|---|---|
| 0 | Repository setup | ✅ Complete |
| 1 | Infrastructure discovery | ✅ Complete |
| 2 | Linux and firewall preparation | ✅ Complete |
| 3 | Container runtime - containerd | 🔄 Next |
| 4 | Kubernetes installation | Not started |
| 5 | Kubernetes control plane | Not started |
| 6 | Worker node join | Not started |
| 7 | Cilium CNI | Not started |
| 8 | Hubble observability | Not started |
| 9 | AI applications | Not started |
| 10 | Zero-trust security | Not started |


## Lab Environment

This project currently uses two Ubuntu 22.04 LTS virtual machines.

| Role | CPU | RAM | Storage |
|---|---:|---:|---:|
| Kubernetes Control Plane | 2 vCPU | ~8 GB | 20 GB |
| Kubernetes Worker | 2 vCPU | ~8 GB | 20 GB |

The nodes communicate over a private network.

### Node Naming

- `k8s-control`
- `k8s-worker1`

The underlying lab-provider hostnames are intentionally not used in
project documentation.
