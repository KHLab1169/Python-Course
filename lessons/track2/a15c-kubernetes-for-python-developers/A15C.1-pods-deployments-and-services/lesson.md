# Pods, Deployments and Services

Run a containerised Python app on Kubernetes: what a cluster, a Pod, a Deployment and a Service are, how to describe them in YAML and apply them with kubectl, and how to try it all on your own computer with kind.

## Idea

A15.4 and A10.5 packaged an app as a Docker image and ran one container. In production you want several copies, restarted when they crash, spread over several machines, updated without downtime, and reachable at one stable address. **Kubernetes** does that: you describe what you want in YAML (**declarative**), and its controllers keep changing the cluster until it matches, and keep it that way.

**The pieces.** A **cluster** is a set of machines (**nodes**) run by a control plane. A **Pod** is the smallest thing Kubernetes runs: one container (sometimes a few that belong together) with its own IP address. Pods are disposable: when one dies, it's replaced by a new one with a new address. You rarely create Pods yourself. A **Deployment** says "keep N Pods like this template running", replaces any that die, and rolls out a new version gradually when you change the image. A **Service** gives a set of Pods one stable name and address inside the cluster (`http://greeter` from any other Pod) and spreads requests over the Pods that are ready.

**Labels connect them.** The Deployment's Pod template puts a label on every Pod (`app: greeter`); the Deployment's `selector` and the Service's `selector` find Pods by that label. A Service whose selector doesn't match any Pod's labels is the most common first mistake: it exists, and sends traffic nowhere.

**kubectl and kind.** `kubectl apply -f k8s/` sends your YAML to the cluster; `kubectl get pods`, `describe`, `logs` and `port-forward` show what happened and let you reach a Service from your computer. **kind** ("Kubernetes in Docker") runs a whole cluster inside Docker containers on your computer: `kind create cluster`, then `kind load docker-image greeter:1.0` copies your local image into it, so you can practise without a cloud account.

**Images are referenced by tag.** Always use a version tag you control (`greeter:1.0`, or a git commit hash), never `latest`: with `latest`, two Pods of the same Deployment can run different code, and rolling back means nothing.

## How

- Install Docker, kubectl and kind; `kind create cluster --name course`.
- `docker build -t greeter:1.0 .`, then `kind load docker-image greeter:1.0 --name course`.
- A Deployment: `replicas`, `selector.matchLabels`, and a `template` with the same labels and the container.
- A Service: `selector` with the Pods' labels; `port` (the Service's) and `targetPort` (the container's).
- `kubectl apply -f k8s/`, `kubectl get pods -o wide`, `kubectl describe pod NAME`, `kubectl logs NAME`.
- `kubectl port-forward service/greeter 8080:80`, then open `http://localhost:8080`. It connects to one of the Service's Pods, which is enough to try the app.
- `kubectl delete -f k8s/` removes what you applied; `kind delete cluster --name course` removes the cluster.

## Common mistakes

**Selector and labels that don't match.** The Deployment refuses to start; or the Service has no endpoints and every request fails. `kubectl get endpointslices -l kubernetes.io/service-name=greeter` shows which Pod addresses a Service found. (The older `kubectl get endpoints greeter` still works, but prints a deprecation warning since Kubernetes 1.33: EndpointSlices replace Endpoints.)

**Using `latest` as the image tag.** Different Pods may pull different images, and nothing records what ran. Tag every build.

**Treating a Pod like a server.** Its files, its IP address and the Pod itself go away when it's replaced. Anything that must survive goes in a database or a volume.

**Editing objects with `kubectl edit` in production.** The YAML in git no longer describes the cluster, and the next `apply` undoes your fix. Change the YAML, then apply it.

## Key points

- Kubernetes keeps the cluster matching the YAML you apply.
- Pods are disposable; Deployments keep N of them running and roll out new versions.
- Services give Pods a stable name and spread requests over the ready ones; labels and selectors connect them.
- kind runs a real cluster on your computer; tag every image.
