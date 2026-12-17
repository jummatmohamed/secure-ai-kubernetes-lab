# Phase 8 - Hubble Observability

## Objective
Enable Hubble Relay and Hubble UI on an existing two-node Kubernetes cluster using Cilium 1.20.5, and observe workload network flows without publicly exposing the UI.

## Lab baseline
- Kubernetes: v1.35.12; containerd: 2.2.1
- Cilium Helm chart and agent: v1.20.5; Cilium CLI: v0.20.3
- Nodes: `k8s-control`, `k8s-worker1` (both Ready when Cilium was validated)
- Node network: `172.31.0.0/20`
- Pod CIDR: `10.10.0.0/16`; Service CIDR: `10.96.0.0/12`
- Cilium IPAM: `kubernetes`; routing: `tunnel`; protocol: `vxlan`
- UFW: enabled; default deny incoming and routed traffic, with explicit private node and pod-network exceptions

## Architecture
1. Cilium agents collect network-flow events on each node.
2. Hubble Relay aggregates flows from Cilium agents via the internal `hubble-peer` service.
3. Hubble UI displays service dependencies and flows, keyed to Kubernetes workload identities.
4. Access from Windows uses two local forwards: the UI Service to control-node loopback, then authenticated SSH to Windows loopback.

## Implementation and verification checklist
- [x] Cilium agents healthy on both nodes.
- [x] Hubble Relay enabled (`cilium hubble enable --ui`) and healthy.
- [x] Hubble UI deployed and healthy.
- [x] Internal peer TCP connectivity verified from a worker-hosted debug pod to both node listeners on port 4244.
- [x] `hubble-peer.kube-system.svc.cluster.local:443` resolves and accepts TCP connections.
- [x] Hubble UI rendered in a Windows browser through a secure localhost tunnel.
- [ ] Capture `hubble status` with connected nodes count.
- [ ] Record an explicitly verified `FORWARDED` flow using Hubble CLI.
- [ ] Apply a test ingress deny policy and record a `DROPPED` verdict.
- [ ] Delete the temporary policy and verify connectivity is restored.
- [ ] Remove temporary test pods/services and record cleanup.

## Reproduce UI access securely
On the control node, run and keep it running:

```bash
kubectl -n kube-system port-forward service/hubble-ui 12000:80 --address 127.0.0.1
```

From Windows PowerShell, using the **actual SSH endpoint and port** provided by the lab provider, run and keep it running:

```powershell
ssh -N -p <SSH_PORT> -L 12000:127.0.0.1:12000 cloud_user@<PUBLIC_SSH_HOST>
```

Open `http://127.0.0.1:12000` in the Windows browser. Neither UI port 12000 nor Hubble Relay port 4245 needs public exposure. Never commit a real SSH key, token, public access hostname, or credentials.

## Test evidence to collect
1. Sanitized `cilium status` showing Hubble Relay `OK`, `hubble-ui` Ready, and agents `2/2`.
2. Sanitized Hubble UI screenshot showing the `default` namespace and pod/service flows.
3. A CLI flow record proving `FORWARDED` traffic from `hubble-client` to `hubble-server`.
4. A CLI flow record proving `DROPPED` traffic after the temporary ingress policy.
5. A successful request after policy removal.

## Definition of done
Relay and UI are healthy; SSH tunnel works without public Hubble exposure; both allowed and denied behaviors are captured and reproducible; test resources are removed.

## Status
**Infrastructure/UI complete; policy-controlled allow/deny evidence remains to be captured.**
