# A fake "model" that asks for a tool once, then answers using the result.
def fake_model(messages):
    last = messages[-1]
    if last["role"] == "user" and "tool_result" not in last:
        return {"tool": "add", "args": {"a": 19, "b": 23}}
    return {"text": f"The answer is {last['tool_result']}."}

TOOLS = {"add": lambda a, b: a + b}

messages = [{"role": "user", "content": "What is 19 + 23?"}]
for step in range(1, 5):
    reply = fake_model(messages)
    messages.append({"role": "assistant", **reply})
    if "tool" not in reply:
        print(f"step {step}: model says: {reply['text']}")
        break
    result = TOOLS[reply["tool"]](**reply["args"])
    print(f"step {step}: model calls {reply['tool']}{tuple(reply['args'].values())} -> {result}")
    messages.append({"role": "user", "tool_result": result})
