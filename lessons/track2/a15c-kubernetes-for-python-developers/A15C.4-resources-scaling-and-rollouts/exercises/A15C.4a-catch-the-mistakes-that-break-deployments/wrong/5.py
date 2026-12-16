# --- check_manifests.py ---
import sys

import yaml


def pod_spec(doc):
    return doc.get("spec", {}).get("template", {}).get("spec", {})


def pod_labels(doc):
    return doc.get("spec", {}).get("template", {}).get("metadata", {}).get("labels", {})


def matches(selector, labels):
    return bool(selector) and selector.items() <= labels.items()


def deployment_problems(doc):
    found = []
    name = doc["metadata"]["name"]
    pod = pod_spec(doc)
    if not pod.get("securityContext", {}).get("runAsNonRoot"):
        found.append(f"{name}: set securityContext.runAsNonRoot: true")
    for c in pod.get("containers", []):
        where = f"{name}/{c['name']}"
        image = c.get("image", "")
        if ":" not in image.rsplit("/", 1)[-1] or image.endswith(":latest"):
            found.append(f"{where}: pin the image to a version tag, not {image!r}")
        resources = c.get("resources", {})
        if "memory" not in resources.get("requests", {}) or "memory" not in resources.get("limits", {}):
            found.append(f"{where}: set a memory request and limit")
        if "readinessProbe" not in c:
            found.append(f"{where}: add a readinessProbe")
    if not matches(doc["spec"].get("selector", {}).get("matchLabels", {}), pod_labels(doc)):
        found.append(f"{name}: spec.selector.matchLabels must be in the Pod template's labels")
    uses_claim = any("persistentVolumeClaim" in v for v in pod.get("volumes", []))
    replicas = doc["spec"].get("replicas", 1)
    strategy = doc["spec"].get("strategy", {}).get("type", "RollingUpdate")
    if uses_claim and (replicas != 1 or strategy != "Recreate"):
        found.append(f"{name}: a volume claim needs replicas: 1 and strategy Recreate, so two Pods never share it")
    return found


def problems(docs):
    docs = [d for d in docs if d]
    deployments = [d for d in docs if d.get("kind") == "Deployment"]
    found = []
    for doc in deployments:
        found += deployment_problems(doc)
    for doc in docs:
        if doc.get("kind") == "Service":
            selector = doc.get("spec", {}).get("selector", {})
            if not any(matches(selector, pod_labels(d)) for d in deployments[:1]):
                found.append(f"{doc['metadata']['name']}: the Service's selector matches no Deployment's Pods")
    return found


def main(paths):
    docs = []
    for path in paths:
        with open(path) as f:
            docs += list(yaml.safe_load_all(f))
    found = problems(docs)
    print("\n".join(found) or "all manifests pass")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
# --- test_check_manifests.py ---
import copy

import pytest

from check_manifests import main, problems

GOOD = {
    "kind": "Deployment",
    "metadata": {"name": "web"},
    "spec": {
        "selector": {"matchLabels": {"app": "web"}},
        "template": {
            "metadata": {"labels": {"app": "web", "tier": "front"}},
            "spec": {
                "securityContext": {"runAsNonRoot": True},
                "containers": [{
                    "name": "web",
                    "image": "web:1.0",
                    "resources": {"requests": {"memory": "128Mi"}, "limits": {"memory": "256Mi"}},
                    "readinessProbe": {"httpGet": {"path": "/readyz", "port": 8000}},
                }],
            },
        },
    },
}
SERVICE = {"kind": "Service", "metadata": {"name": "web"}, "spec": {"selector": {"app": "web"}}}


def deployment(**changes):
    doc = copy.deepcopy(GOOD)
    for path, value in changes.items():
        *keys, last = path.split("__")
        target = doc
        for key in keys:
            target = target[key]
        target[last] = value
    return doc


def container(**changes):
    doc = copy.deepcopy(GOOD)
    doc["spec"]["template"]["spec"]["containers"][0].update(changes)
    return doc


def test_good_manifests_pass():
    assert problems([GOOD, SERVICE, None]) == []


@pytest.mark.parametrize("image", ["web", "web:latest", "registry.example.com:5000/web"])
def test_image_must_be_pinned(image):
    assert any("pin the image" in p for p in problems([container(image=image)]))


def test_registry_port_is_not_a_tag():
    assert problems([container(image="registry.example.com:5000/web:1.0")]) == []


def test_memory_request_and_limit():
    assert problems([container(resources={"requests": {"memory": "1Gi"}})]) == ["web/web: set a memory request and limit"]


def test_readiness_probe():
    doc = copy.deepcopy(GOOD)
    del doc["spec"]["template"]["spec"]["containers"][0]["readinessProbe"]
    assert problems([doc]) == ["web/web: add a readinessProbe"]


def test_run_as_non_root():
    doc = deployment(spec__template__spec__securityContext={})
    assert problems([doc]) == ["web: set securityContext.runAsNonRoot: true"]


def test_a_service_that_selects_nothing():
    service = copy.deepcopy(SERVICE)
    service["spec"]["selector"] = {"app": "web-frontend"}
    assert problems([GOOD, service]) == ["web: the Service's selector matches no Deployment's Pods"]


def test_a_service_needs_every_selector_label():
    service = copy.deepcopy(SERVICE)
    service["spec"]["selector"] = {"app": "web", "tier": "back"}
    assert len(problems([GOOD, service])) == 1


def test_a_service_alone_selects_nothing():
    assert problems([SERVICE]) == ["web: the Service's selector matches no Deployment's Pods"]


def test_deployment_selector_must_match_its_template():
    doc = deployment(spec__selector={"matchLabels": {"app": "api"}})
    assert problems([doc]) == ["web: spec.selector.matchLabels must be in the Pod template's labels"]


CLAIM = [{"name": "data", "persistentVolumeClaim": {"claimName": "web-data"}}]


@pytest.mark.parametrize(
    "replicas, strategy, ok",
    [(1, None, False), (1, "RollingUpdate", False), (2, "Recreate", False), (1, "Recreate", True)],
)
def test_shared_volume_claims(replicas, strategy, ok):
    doc = deployment(spec__replicas=replicas, spec__template__spec__volumes=CLAIM)
    if strategy:
        doc["spec"]["strategy"] = {"type": strategy}
    assert (problems([doc]) == []) is ok


def test_main_reads_several_files_together(tmp_path, capsys):
    (tmp_path / "deploy.yaml").write_text("kind: Deployment\n" + __import__("yaml").safe_dump({k: v for k, v in GOOD.items() if k != "kind"}))
    (tmp_path / "svc.yaml").write_text("kind: Service\nmetadata: {name: web}\nspec: {selector: {app: web}}\n")
    assert main([str(tmp_path / "deploy.yaml"), str(tmp_path / "svc.yaml")]) == 0
    assert main([str(tmp_path / "svc.yaml")]) == 1
    assert "matches no Deployment" in capsys.readouterr().out
