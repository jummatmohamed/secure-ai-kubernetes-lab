# Phase 1 - Infrastructure Baseline

## Objective

Validate that the available Linux servers meet the requirements for
building the Kubernetes lab.

## Environment

Two Ubuntu 22.04 LTS servers are used:

- 1 Kubernetes control-plane node
- 1 Kubernetes worker node

Each node provides approximately:

- 2 vCPU
- 8 GB RAM
- 20 GB storage
- Ubuntu 22.04 LTS
- Linux kernel 6.8
- Private IPv4 connectivity
- No swap

## Network

Both Kubernetes nodes reside on the same private network and have
bidirectional IP connectivity.

Local hostname mappings provide the following logical names:

- `k8s-control`
- `k8s-worker1`

## Validation Performed

The following were validated before Kubernetes installation:

- Linux distribution and kernel
- CPU capacity
- available memory
- storage
- interface addressing
- routing
- swap state
- node-to-node connectivity
- existing container runtime
- existing Kubernetes installation

## Result

PASS

Both servers meet the requirements selected for this lab and are ready
for Kubernetes host preparation.
