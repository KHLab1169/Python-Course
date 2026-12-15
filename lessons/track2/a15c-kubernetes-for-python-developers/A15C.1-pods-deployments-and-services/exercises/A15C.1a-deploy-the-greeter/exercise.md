# Deploy the greeter

Build the worked example's app into an image tagged greeter:1.0 (a Dockerfile in the style of A10.5, running gunicorn on port 8000 as a non-root user) and run it on a kind cluster: a Deployment with two replicas and a Service named greeter on port 80. Check with kubectl that both Pods are running and that the Service lists both addresses as endpoints, then reach it through a port-forward.

Then break it on purpose: change the Service's selector to app: greeter-web and apply it. Write down what kubectl get endpointslices -l kubernetes.io/service-name=greeter, a new port-forward, and a request from inside the cluster show, and fix it. Finally, scale to four replicas with one change to the YAML.

Hand in the Dockerfile, the YAML, and your notes on what each command showed.

## Hints

- kind can't pull an image that only exists on your computer: kind load docker-image greeter:1.0 --name course.
- If a Pod is stuck in ImagePullBackOff, kubectl describe pod NAME says why: usually the image wasn't loaded, or the tag differs.
- A port-forward connects to one Pod directly: one started before the change keeps working, and a new one has no Pod to connect to, so it waits and then gives up. Ask from inside the cluster to see what the Service does: kubectl run try-it --rm -i --restart=Never --image=curlimages/curl --command -- curl -s greeter/
- Scaling is changing replicas: 4 and applying again; kubectl scale works too, but then git no longer describes the cluster.

## Explanation

Breaking the selector shows the most common Kubernetes mistake from the outside: the Service exists and looks fine, but its endpoint list is empty, so nothing can reach the app. Changing replicas in the YAML and applying it keeps the file in git as the description of what runs, which is the point of working declaratively.

## Checklist

- greeter:1.0 is built, loaded into kind, and runs as two Pods
- The Service lists both Pod addresses; a request through a port-forward works
- The broken selector's symptoms are written down, and it's fixed
- Scaled to four replicas by changing the YAML
