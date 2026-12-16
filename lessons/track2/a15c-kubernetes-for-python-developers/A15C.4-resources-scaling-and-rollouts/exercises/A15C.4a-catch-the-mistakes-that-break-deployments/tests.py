"""Hidden tests for exercise A15C.4a, "Catch the mistakes that break deployments".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('The old rules still hold', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'yaml'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_the_old_rules_still_hold():
    def find(name, module):
        import importlib.util, pathlib, sys
        if name in ns:
            return ns[name]
        files = [p for p in pathlib.Path(".").rglob("*.py") if not p.name.startswith(("test_", "conftest"))]
        for path in sorted(files, key=lambda p: p.stem != module and p.parent.name != module):
            parts = path.with_suffix("").parts
            if parts[-1] == "__init__":
                parts = parts[:-1]
            for start in range(len(parts)):
                sys.path.insert(0, str(pathlib.Path(*path.parts[:start]).resolve()))
                try:
                    found = importlib.import_module(".".join(parts[start:]))
                except ImportError:
                    continue
                if hasattr(found, name):
                    return getattr(found, name)
        raise AssertionError(f"Define {name} in {module}.py (the task names it)")

    import copy
    problems = find("problems", "check_manifests")
    WEB = {
        "apiVersion": "apps/v1", "kind": "Deployment", "metadata": {"name": "web"},
        "spec": {
            "selector": {"matchLabels": {"app": "web"}},
            "template": {
                "metadata": {"labels": {"app": "web", "tier": "front"}},
                "spec": {
                    "securityContext": {"runAsNonRoot": True},
                    "containers": [{"name": "web", "image": "web:1.0", "resources": {"requests": {"memory": "128Mi"}, "limits": {"memory": "256Mi"}}, "readinessProbe": {"httpGet": {"path": "/readyz", "port": 8000}}}]}}}}
    def service(**selector):
        return {"apiVersion": "v1", "kind": "Service", "metadata": {"name": "front-door"}, "spec": {"selector": selector, "ports": [{"port": 80}]}}
    def changed(change):
        doc = copy.deepcopy(WEB)
        change(doc["spec"], doc["spec"]["template"]["spec"], doc["spec"]["template"]["spec"]["containers"][0])
        return doc
    def passes(docs, what):
        got = list(problems(docs))
        assert got == [], f"{what} is fine, but problems returned {got}"
    def fails(docs, what, name):
        got = list(problems(docs))
        assert got, f"{what} should be a problem, but problems found none"
        assert any(name in str(line) for line in got), f"the line about {what} should name {name}, but problems returned {got}"

    passes([WEB], "a Deployment that follows every rule")
    passes([changed(lambda spec, pod, c: c.update(image="registry.example.com:5000/web:1.0"))], "an image from registry.example.com:5000 with the tag 1.0")
    for image in ("web", "web:latest"):
        fails([changed(lambda spec, pod, c: c.update(image=image))], f"the image {image!r}", "web")
    fails([changed(lambda spec, pod, c: c["resources"].pop("limits"))], "a container without a memory limit", "web")
    fails([changed(lambda spec, pod, c: c.pop("readinessProbe"))], "a container without a readinessProbe", "web")
    fails([changed(lambda spec, pod, c: pod.pop("securityContext"))], "a Pod without runAsNonRoot", "web")


@case('Services select a Deployment', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'yaml'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_services_select_a_deployment():
    def find(name, module):
        import importlib.util, pathlib, sys
        if name in ns:
            return ns[name]
        files = [p for p in pathlib.Path(".").rglob("*.py") if not p.name.startswith(("test_", "conftest"))]
        for path in sorted(files, key=lambda p: p.stem != module and p.parent.name != module):
            parts = path.with_suffix("").parts
            if parts[-1] == "__init__":
                parts = parts[:-1]
            for start in range(len(parts)):
                sys.path.insert(0, str(pathlib.Path(*path.parts[:start]).resolve()))
                try:
                    found = importlib.import_module(".".join(parts[start:]))
                except ImportError:
                    continue
                if hasattr(found, name):
                    return getattr(found, name)
        raise AssertionError(f"Define {name} in {module}.py (the task names it)")

    import copy
    problems = find("problems", "check_manifests")
    WEB = {
        "apiVersion": "apps/v1", "kind": "Deployment", "metadata": {"name": "web"},
        "spec": {
            "selector": {"matchLabels": {"app": "web"}},
            "template": {
                "metadata": {"labels": {"app": "web", "tier": "front"}},
                "spec": {
                    "securityContext": {"runAsNonRoot": True},
                    "containers": [{"name": "web", "image": "web:1.0", "resources": {"requests": {"memory": "128Mi"}, "limits": {"memory": "256Mi"}}, "readinessProbe": {"httpGet": {"path": "/readyz", "port": 8000}}}]}}}}
    def service(**selector):
        return {"apiVersion": "v1", "kind": "Service", "metadata": {"name": "front-door"}, "spec": {"selector": selector, "ports": [{"port": 80}]}}
    def changed(change):
        doc = copy.deepcopy(WEB)
        change(doc["spec"], doc["spec"]["template"]["spec"], doc["spec"]["template"]["spec"]["containers"][0])
        return doc
    def passes(docs, what):
        got = list(problems(docs))
        assert got == [], f"{what} is fine, but problems returned {got}"
    def fails(docs, what, name):
        got = list(problems(docs))
        assert got, f"{what} should be a problem, but problems found none"
        assert any(name in str(line) for line in got), f"the line about {what} should name {name}, but problems returned {got}"

    passes([WEB, service(app="web")], "a Service that selects app: web")
    passes([service(app="web", tier="front"), WEB], "a Service before its Deployment, with both labels")
    other = changed(lambda spec, pod, c: (spec["selector"]["matchLabels"].update(app="api"), spec["template"]["metadata"]["labels"].update(app="api")))
    passes([WEB, other, service(app="api")], "a Service that selects the second of two Deployments")
    fails([WEB, service(app="web-frontend")], "a Service whose selector matches no Pods", "front-door")
    fails([WEB, service(app="web", tier="back")], "a Service of which only one of two labels matches", "front-door")
    fails([service(app="web")], "a Service without any Deployment", "front-door")


@case('A Deployment selects its own Pods', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'yaml'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_a_deployment_selects_its_own_pods():
    def find(name, module):
        import importlib.util, pathlib, sys
        if name in ns:
            return ns[name]
        files = [p for p in pathlib.Path(".").rglob("*.py") if not p.name.startswith(("test_", "conftest"))]
        for path in sorted(files, key=lambda p: p.stem != module and p.parent.name != module):
            parts = path.with_suffix("").parts
            if parts[-1] == "__init__":
                parts = parts[:-1]
            for start in range(len(parts)):
                sys.path.insert(0, str(pathlib.Path(*path.parts[:start]).resolve()))
                try:
                    found = importlib.import_module(".".join(parts[start:]))
                except ImportError:
                    continue
                if hasattr(found, name):
                    return getattr(found, name)
        raise AssertionError(f"Define {name} in {module}.py (the task names it)")

    import copy
    problems = find("problems", "check_manifests")
    WEB = {
        "apiVersion": "apps/v1", "kind": "Deployment", "metadata": {"name": "web"},
        "spec": {
            "selector": {"matchLabels": {"app": "web"}},
            "template": {
                "metadata": {"labels": {"app": "web", "tier": "front"}},
                "spec": {
                    "securityContext": {"runAsNonRoot": True},
                    "containers": [{"name": "web", "image": "web:1.0", "resources": {"requests": {"memory": "128Mi"}, "limits": {"memory": "256Mi"}}, "readinessProbe": {"httpGet": {"path": "/readyz", "port": 8000}}}]}}}}
    def service(**selector):
        return {"apiVersion": "v1", "kind": "Service", "metadata": {"name": "front-door"}, "spec": {"selector": selector, "ports": [{"port": 80}]}}
    def changed(change):
        doc = copy.deepcopy(WEB)
        change(doc["spec"], doc["spec"]["template"]["spec"], doc["spec"]["template"]["spec"]["containers"][0])
        return doc
    def passes(docs, what):
        got = list(problems(docs))
        assert got == [], f"{what} is fine, but problems returned {got}"
    def fails(docs, what, name):
        got = list(problems(docs))
        assert got, f"{what} should be a problem, but problems found none"
        assert any(name in str(line) for line in got), f"the line about {what} should name {name}, but problems returned {got}"

    fails([changed(lambda spec, pod, c: spec["selector"]["matchLabels"].update(app="api"))], "a selector that isn't in the Pod template's labels", "web")
    fails([changed(lambda spec, pod, c: spec["selector"]["matchLabels"].update(stage="test"))], "a selector with one label that the Pod template doesn't have", "web")


@case('Volume claims', setup="import sys\nfrom unittest.mock import MagicMock\nfor name in ('pytest', 'yaml'):\n    sys.modules[name] = MagicMock()\n    sys.modules[name].__fake__ = True\n")
def test_volume_claims():
    def find(name, module):
        import importlib.util, pathlib, sys
        if name in ns:
            return ns[name]
        files = [p for p in pathlib.Path(".").rglob("*.py") if not p.name.startswith(("test_", "conftest"))]
        for path in sorted(files, key=lambda p: p.stem != module and p.parent.name != module):
            parts = path.with_suffix("").parts
            if parts[-1] == "__init__":
                parts = parts[:-1]
            for start in range(len(parts)):
                sys.path.insert(0, str(pathlib.Path(*path.parts[:start]).resolve()))
                try:
                    found = importlib.import_module(".".join(parts[start:]))
                except ImportError:
                    continue
                if hasattr(found, name):
                    return getattr(found, name)
        raise AssertionError(f"Define {name} in {module}.py (the task names it)")

    import copy
    problems = find("problems", "check_manifests")
    WEB = {
        "apiVersion": "apps/v1", "kind": "Deployment", "metadata": {"name": "web"},
        "spec": {
            "selector": {"matchLabels": {"app": "web"}},
            "template": {
                "metadata": {"labels": {"app": "web", "tier": "front"}},
                "spec": {
                    "securityContext": {"runAsNonRoot": True},
                    "containers": [{"name": "web", "image": "web:1.0", "resources": {"requests": {"memory": "128Mi"}, "limits": {"memory": "256Mi"}}, "readinessProbe": {"httpGet": {"path": "/readyz", "port": 8000}}}]}}}}
    def service(**selector):
        return {"apiVersion": "v1", "kind": "Service", "metadata": {"name": "front-door"}, "spec": {"selector": selector, "ports": [{"port": 80}]}}
    def changed(change):
        doc = copy.deepcopy(WEB)
        change(doc["spec"], doc["spec"]["template"]["spec"], doc["spec"]["template"]["spec"]["containers"][0])
        return doc
    def passes(docs, what):
        got = list(problems(docs))
        assert got == [], f"{what} is fine, but problems returned {got}"
    def fails(docs, what, name):
        got = list(problems(docs))
        assert got, f"{what} should be a problem, but problems found none"
        assert any(name in str(line) for line in got), f"the line about {what} should name {name}, but problems returned {got}"

    def with_claim(**more):
        def change(spec, pod, c):
            pod["volumes"] = [{"name": "tmp", "emptyDir": {}}, {"name": "data", "persistentVolumeClaim": {"claimName": "web-data"}}]
            spec.update(more)
        return changed(change)
    passes([with_claim(replicas=1, strategy={"type": "Recreate"})], "a claim with replicas: 1 and strategy Recreate")
    passes([with_claim(strategy={"type": "Recreate"})], "a claim with strategy Recreate and no replicas (the default is 1)")
    passes([changed(lambda spec, pod, c: (spec.update(replicas=3), pod.update(volumes=[{"name": "tmp", "emptyDir": {}}])))], "three replicas with only an emptyDir volume")
    fails([with_claim(replicas=2, strategy={"type": "Recreate"})], "a claim with replicas: 2", "web")
    fails([with_claim(replicas=1)], "a claim without a strategy (the default is RollingUpdate)", "web")
    fails([with_claim(strategy={"type": "RollingUpdate"})], "a claim with strategy RollingUpdate", "web")
