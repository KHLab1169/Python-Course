# Install Docker, kubectl and kind first (see the links at the top of the chapter).
kind create cluster --name course
docker build -t greeter:1.0 .
kind load docker-image greeter:1.0 --name course
kubectl apply -f greeter.yaml
kubectl get pods -o wide              # three greeter-... Pods, Running
kubectl get endpointslices -l kubernetes.io/service-name=greeter   # the three Pod addresses behind the Service
kubectl port-forward service/greeter 8080:80 &   # picks one Pod and connects to it directly
sleep 2
curl -s localhost:8080/; echo                    # one reply, always from that same Pod
# The Service spreads requests over its Pods, so ask it from inside the cluster:
kubectl run try-it --rm -i --restart=Never --image=curlimages/curl --command -- \
  sh -c 'for i in 1 2 3 4 5 6; do curl -s greeter/; echo; done'
kill %1                                           # stop the port-forward
kubectl logs deployment/greeter       # the logs of one of the Pods
kind delete cluster --name course     # when you're done
