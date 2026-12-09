import json

def make_scripted_model():
    plan = iter([
        {"tool": "run_tests", "input": {}},
        {"tool": "write_test", "input": {"content": "def test_total(:\n    assert total([1, 2]) == 3"}},
        {"tool": "write_test", "input": {"content": "def test_total():\n    assert total([1, 2]) == 3\n\ndef test_empty():\n    assert total([]) == 0"}},
        {"tool": "run_tests", "input": {}},
        {"final": "Coverage target reached."},
    ])
    return lambda messages: next(plan)

state = {"tests": "", "coverage": 0}

def run_tool(name, args):
    if name == "write_test":
        try:
            compile(args["content"], "test_generated.py", "exec")
        except SyntaxError as error:
            return {"is_error": True, "content": f"SyntaxError line {error.lineno}: {error.msg}"}
        state["tests"] = args["content"]
        return {"content": "saved"}
    if name == "run_tests":
        state["coverage"] = 50 + 25 * state["tests"].count("def test_")
        return {"content": json.dumps({"passed": state["tests"].count("def test_"), "coverage": state["coverage"], "missing_lines": [] if state["coverage"] >= 100 else [7, 8]})}
    return {"is_error": True, "content": f"unknown tool {name}"}

def agent(model, max_steps=8, target=90):
    messages, log = [{"role": "user", "content": "Write tests for pricing.py"}], []
    for step in range(1, max_steps + 1):
        reply = model(messages)
        if "final" in reply:
            log.append((step, "final", reply["final"]))
            break
        result = run_tool(reply["tool"], reply["input"])
        messages += [{"role": "assistant", "tool": reply["tool"]}, {"role": "tool", **result}]
        log.append((step, reply["tool"], ("ERROR " if result.get("is_error") else "") + result["content"]))
        if state["coverage"] >= target:
            log.append((step, "stop", f"target {target}% reached"))
            break
    else:
        log.append((max_steps, "stop", "step limit"))
    return log

for entry in agent(make_scripted_model()):
    print(*entry)