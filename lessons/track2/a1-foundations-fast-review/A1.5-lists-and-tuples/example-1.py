bad = [[0] * 3] * 3
bad[0][0] = 9
print(bad, "- one inner list, three references")
good = [[0] * 3 for _ in range(3)]
good[0][0] = 9
print(good)

import copy
team = [["Ada", ["python"]], ["Linus", ["c"]]]
shallow, deep = team.copy(), copy.deepcopy(team)
team[0][1].append("math")
print(shallow[0], deep[0])