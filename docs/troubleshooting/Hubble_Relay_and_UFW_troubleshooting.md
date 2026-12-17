# Troubleshooting - Hubble Relay readiness with UFW

## Symptoms
- Deployment `hubble-relay`: `0/1` available, eventually `ProgressDeadlineExceeded`.
- Relay pod `CrashLoopBackOff`: startup probe `NOT_SERVING`.
- Relay log: TCP timeout dialing the internal `hubble-peer` ClusterIP service on port 443.
- At the time, Cilium agents and operator were healthy.

## Investigation
1. `kubectl describe pod -n kube-system <relay-pod>` showed startup-health failures.
2. Relay logs identified the attempted `hubble-peer` service connection.
3. UFW remained enabled with default incoming and routed traffic denied.
4. Private-node allow rules did not cover all pod-originated traffic paths.
5. Checked both hosts' rules; added route/inbound allowances needed for pod-to-service and Hubble peer connections while retaining default-deny.
6. From `hubble-debug` on `k8s-worker1`, tested:
   - TCP `172.31.4.245:4244`: open.
   - TCP `172.31.7.221:4244`: open.
   - DNS `hubble-peer.kube-system.svc.cluster.local`: resolved.
   - TCP `hubble-peer.kube-system.svc.cluster.local:443`: open.
7. Restarted Relay; `cilium status` subsequently reported `Hubble Relay: OK` and Relay `1/1 Ready`.

## Caution on root cause
The observed connectivity tests and recovery are consistent with missing UFW allowances, **but there was no captured packet-drop trace pinpointing a single UFW rule as the definitive cause**. Do not report stronger proof than collected.

## Future hardening
- Inventory every UFW rule, its source, purpose, and path.
- Restrict broad CIDR rules where feasible. The private node `/20` is assumed to be trusted for this lab, not automatically for production.
- Verify policy and routing across pod-to-pod, pod-to-service, and pod-to-host paths.
- Keep the host's default routed policy set to deny.
- Keep Hubble Relay and UI private; use SSH forwarding for remote access.

## Useful verification commands
```bash
kubectl get pods -n kube-system | grep hubble
kubectl get svc,endpointslice -n kube-system | grep hubble
kubectl logs -n kube-system deployment/hubble-relay --tail=100
cilium status
sudo ufw status numbered
sudo journalctl -k --since '10 minutes ago' | grep -i 'UFW BLOCK' | tail -30
```
