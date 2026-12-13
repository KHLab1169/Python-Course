# One table instead of nine tests

slugify(title) turns a title into a web address part: lowercase, words joined by "-", anything but letters and digits dropped, and never more than 30 characters (cut at a "-", never mid-word). A suite has nine copy-pasted tests for it, one per title, and two of them expect a ValueError (an empty title, and one with no letters or digits).

Rewrite them as two parametrized tests: one table of titles and the slugs they give, with an id on every row, and one table of titles that raise ValueError. Add a row for a title with accented letters ("Café crème"), marked xfail with a reason, because slugify drops accented letters for now.

Put slugify in slugs.py and the tests in test_slugs.py, and run pytest -v.

## Hints

- Keep the function and its tests in separate files: test_slugs.py starts with from slugs import slugify.
- One table, one behaviour. The ValueError rows don't belong in the value table: an if inside the test would hide which branch failed.
- pytest.param("Café crème", "cafe-creme", marks=pytest.mark.xfail(reason="accents are dropped")) keeps the known gap visible in every run.
- Use pytest.raises(ValueError, match="...") so the test also checks the message.

## Explanation

The nine tests became two tables that read like the rules of slugify, and the ids make a failure name the rule it broke. The xfail row documents a known gap without hiding it: once accents are handled it shows as XPASS, and that's your cue to remove the mark. Keeping errors in their own table means neither test needs an if.

## Checklist

- slugify is in slugs.py, the tests in test_slugs.py
- One parametrized test for the values, with an id on every row
- One parametrized test for the titles that raise ValueError, using pytest.raises with match
- The accented title is a pytest.param row marked xfail with a reason
- pytest -v shows every case by name, and the run passes
