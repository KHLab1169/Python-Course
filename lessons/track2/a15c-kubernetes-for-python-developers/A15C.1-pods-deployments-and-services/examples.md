# Examples for A15C.1

## Worked example: An app that says which Pod answered

A tiny stateless Flask app, the one this chapter deploys. Kubernetes sets each container's `HOSTNAME` to its Pod's name, so the reply shows which copy answered; when you run it on your computer it shows your computer's name instead (here the script sets it, to show the idea). `/healthz` is for the next lesson. Build it into an image with the Dockerfile style from A10.5, starting gunicorn on port 8000.

## Example 1: A Deployment and a Service

Three copies of `greeter:1.0` and a Service in front of them. The labels on the Pod template (`app: greeter`) are what both the Deployment's and the Service's selectors look for. The Service listens on port 80 and forwards to the containers' port 8000. Apply it with `kubectl apply -f greeter.yaml`.

## Example 2: Trying it with kind

The commands, in order, from an empty computer with Docker installed to three Pods answering through the Service. `kubectl get pods` should list three Pods named `greeter-` followed by random letters, all `Running`; `curl` through the port-forward answers from one Pod, because a port-forward picks a single Pod and talks to it directly. To see the Service share the requests out, the last step runs `curl` six times from a short-lived Pod inside the cluster, where `greeter` is the Service's name: the replies come from different Pods.
