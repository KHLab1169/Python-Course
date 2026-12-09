import trace

def grade(score):
    if score < 0 or score > 100:
        raise ValueError("score must be 0-100")
    if score >= 90:
        return "A"
    if score >= 70:
        return "B"
    return "C"

tracer = trace.Trace(count=True, trace=False)
for s in [95, 75]:                                # our "test suite"
    tracer.runfunc(grade, s)

first = grade.__code__.co_firstlineno
ran = {line for (_, line), n in tracer.results().counts.items()}
body = range(first + 1, first + 8)
for line in body:
    print(f"line {line - first}: {'ran' if line in ran else 'MISSED'}")
print(f"coverage: {sum(l in ran for l in body)}/{len(body)} lines")