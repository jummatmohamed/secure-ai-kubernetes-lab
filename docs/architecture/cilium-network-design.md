# Cilium Network Design

## Objective

Provide Kubernetes pod networking and workload-security enforcement
using Cilium and eBPF.

## Network Allocation

| Network | CIDR | Purpose |
|---|---|---|
| Node network | 172.31.0.0/20 | Kubernetes node communication |
| Pod network | 10.10.0.0/16 | Kubernetes workload addressing |
| Service network | 10.96.0.0/12 | Kubernetes virtual services |

## Cilium Configuration

- Cilium version: 1.20.5
- IPAM: Kubernetes
- Routing mode: tunnel
- Tunnel protocol: VXLAN
- VXLAN transport: UDP 8472
- kube-proxy replacement: disabled
- Hubble: not enabled during initial CNI validation

## Traffic Flow

For cross-node pod communication:

1. A source pod sends a packet toward a pod on another node.
2. Cilium identifies the remote node hosting the destination.
3. The packet is encapsulated in VXLAN.
4. The outer packet uses the Kubernetes node network.
5. The destination node receives traffic on UDP 8472.
6. Cilium decapsulates the packet.
7. The packet is delivered to the destination pod.

## Firewall Design

UFW remains active on both nodes.

Cilium VXLAN traffic is permitted only from the trusted private node
subnet. The VXLAN port is not exposed intentionally to the public
Internet.

## Validation

Cross-node test pods were deployed to separate Kubernetes nodes.

The pods received addresses from different Cilium-managed node ranges,
and bidirectional communication was validated.