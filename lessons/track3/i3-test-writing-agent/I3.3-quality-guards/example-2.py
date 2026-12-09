import ast

CODE = '''
def shipping(total):
    if total >= 50:
        return 0
    return 5 + total // 100
'''

weak_tests = [lambda f: f(10) == 5, lambda f: f(80) == 0]
strong_tests = weak_tests + [lambda f: f(50) == 0, lambda f: f(49) == 5]

class Mutator(ast.NodeTransformer):
    def __init__(self, target):
        self.target, self.count, self.description = target, 0, None
    def visit_Compare(self, node):
        if isinstance(node.ops[0], ast.GtE):
            self.count += 1
            if self.count == self.target:
                node.ops = [ast.Gt()]
                self.description = ">= became >"
        return self.generic_visit(node)
    def visit_Constant(self, node):
        if isinstance(node.value, int) and node.value in (50, 5):
            self.count += 1
            if self.count == self.target:
                self.description = f"{node.value} became {node.value + 1}"
                return ast.copy_location(ast.Constant(node.value + 1), node)
        return node

def mutants():
    for i in range(1, 10):
        m = Mutator(i)
        tree = m.visit(ast.parse(CODE))
        if m.description:
            ns = {}
            exec(compile(ast.fix_missing_locations(tree), "mutant", "exec"), ns)
            yield m.description, ns["shipping"]

for name, tests in [("weak", weak_tests), ("strong", strong_tests)]:
    results = [(desc, not all(t(f) for t in tests)) for desc, f in mutants()]
    killed = sum(k for _, k in results)
    print(f"{name} suite: mutation score {killed}/{len(results)}  survivors: {[d for d, k in results if not k]}")