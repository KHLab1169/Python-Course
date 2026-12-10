# Import aliases

Import math as m and use it. Then import only sqrt and pi from math and use them directly.

## Hints

- import math as m lets you write m.sqrt instead of math.sqrt.
- from math import sqrt, pi brings those two names straight into your program.
- After the from import, call sqrt(81) and use pi with no prefix at all.

## Explanation

import math as m keeps everything inside the module, reached through the new name. from math import sqrt copies just that name into your program. Avoid from math import *, which pours every name in and makes it hard to tell where a name came from.
