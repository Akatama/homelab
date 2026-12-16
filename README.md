# Homelab

This repo contains the Kubernetes manifests and supporting configs for my personal home lab, which is a single-node K3s cluster that I started building in March of 2026.

I originally built my home lab to learn more about running and maintaining Kubernetes outside of a cloud environment. It now hosts my [personal website](https://www.akatama.dev/) and the software supporting it.

## What's Running

- K3s — Single-node Kubernetes cluster
- Django — Personal website
- Postgres — Database and automated backups
- Prometheus and Grafana — Monitoring and observability
- Alertmanager and ntfy — Alerting and notifications
- Cloudflare Tunnel — Public access to my website
- Tailscale — Remote cluster management
- GitHub Actions and Depot — Automated builds and deployments

## Repository Structure

```
homelab/
├── k8s/
│   ├── cloudflare/
│   ├── deployment/
│   ├── monitoring/
│   ├── postgres/
│   ├── website/
│   └── local-path-retain.yaml
└── postgres_tests/
```

The Kubernetes configuration was originally part of my [website repo](https://github.com/akatama/website). I recently moved it into its own repo while preserving its git history. I plan to add more to my home lab in the future.

## Blog Series

I've been documenting the process of building and maintaining my home lab, along with what I've learned along the way, on my personal blog.

- [Home Lab, Part 1: The Dev Environment](https://www.akatama.dev/post/19/)
- [Home Lab, Part 2: Deploying to Prod](https://www.akatama.dev/post/20/)
- [Home Lab, Part 3: Automating the Boring Stuff](https://www.akatama.dev/post/22/)
- [Home Lab, Part 4: Security and Maintenance](https://www.akatama.dev/post/23/)
- [Home Lab Part 5: Cloudflared, Alerts and Sidequests](https://www.akatama.dev/post/24/)

This repo will continue to evolve as I experiment with new ideas and improve how I maintain my home lab. Please follow along both here and on my blog!
