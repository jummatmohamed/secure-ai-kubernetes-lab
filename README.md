# secure-ai-kubernetes-lab
## Project Status

| Phase | Objective | Status |
|---|---|---|
| 0 | Repository setup | ✅ Complete |
| 1 | Infrastructure discovery | ✅ Complete |
| 2 | Linux and firewall preparation | ✅ Complete |
| 3 | Container runtime - containerd | ✅ Complete |
| 4 | Kubernetes installation | ✅ Complete |
| 5 | Kubernetes control plane | ✅ Complete |
| 6 | Worker node join | ✅ Complete |
| 7 | Cilium CNI | ✅ Complete |
| 8 | Hubble observability | ✅ Complete |
| 9 | AI applications | 🔄 In progress |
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

## Software Versions

| Component | Version |
|---|---|
| Ubuntu | 22.04.5 LTS |
| Linux kernel | 6.8 |
| containerd | 2.2.1 |
| Kubernetes | 1.35.12 |
| Cilium | 1.20.5 |
| Cilium CLI | 0.20.3 |

###Hubble observability
Hubble Relay and UI are healthy. The UI has been accessed from Windows through an authenticated SSH tunnel, without opening the UI publicly. Troubleshooting involved a Relay startup timeout to the internal Hubble peer service; direct peer and ClusterIP tests subsequently succeeded after firewall adjustments. Allowed/denied flow evidence is the remaining validation task.

- [Hubble design and validation](docs/architecture/phase-08-hubble-observability.md)
- [Hubble Relay/UFW troubleshooting](docs/troubleshooting/hubble-relay-ufw.md)
