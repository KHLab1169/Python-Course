# Catch the mistakes that break deployments

Extend the worked example's check_manifests.py with three rules that catch real outages. First, every Service's selector must match the Pod labels of at least one Deployment in the same set of files, or the Service has no endpoints. Second, a Deployment's spec.selector.matchLabels must be contained in its own Pod template's labels, or Kubernetes rejects it. Third, a Deployment with more than one replica that mounts a PersistentVolumeClaim must have strategy type Recreate (or exactly one replica), because a ReadWriteOnce volume can't be shared by several Pods during a rolling update.

Checking Services needs every document from every file at once, so change problems to take all documents together. Write test_check_manifests.py with small manifests written as Python dictionaries for each old and new rule.

## Hints

- A selector matches when every key and value in it is in the Pod labels: selector.items() <= labels.items().
- Read all files first into one list of documents, then call problems once.
- replicas defaults to 1 when it isn't set; strategy defaults to RollingUpdate.
- A PVC appears in a Pod spec as a volume with a persistentVolumeClaim key.

## Explanation

All three mistakes produce YAML that the cluster accepts (or rejects with a confusing error) and that looks fine in review. A Service that selects nothing fails silently: the most common Kubernetes outage that a test of the app itself can't catch. Because the check looks across files, it has to see the whole set of documents at once, which is why problems now takes them all together. In CI, the check runs before any kubectl apply.

## Checklist

- Services whose selector matches no Deployment's Pod labels are reported
- A Deployment whose selector doesn't match its own template is reported
- More than one replica plus a PVC requires Recreate
- test_check_manifests.py covers every rule, old and new
