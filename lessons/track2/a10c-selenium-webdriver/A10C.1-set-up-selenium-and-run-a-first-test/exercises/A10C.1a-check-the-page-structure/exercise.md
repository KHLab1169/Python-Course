# Check the page structure

Set up the guestbook project from the worked example and write test_structure.py with three tests: the page has exactly one h1, reading "Guestbook"; the form has a Name field, a Message field and a Sign button; and the second heading reads "Signed so far". Run them headless, then once with HEADED=1 to watch.

## Hints

- find_elements (plural) returns a list, so len(driver.find_elements(By.TAG_NAME, "h1")) == 1 checks there is exactly one.
- The fields have name attributes: By.NAME, "name" and By.NAME, "message".
- The button's text is its label: find it with By.XPATH, "//button[normalize-space()='Sign']", or check driver.find_element(By.TAG_NAME, "button").text.

## Explanation

These tests check what a visitor sees first, so a template change that drops a field or renames the heading fails right away. find_elements never raises: it returns an empty list, which is what makes it the right tool for counting. find_element, by contrast, raises NoSuchElementException when nothing matches, which is a clear failure on its own.

## Checklist

- The project from the worked example runs with pytest
- Three tests: one h1 reading "Guestbook"; the Name and Message fields and the Sign button; the "Signed so far" heading
- They pass headless, and you watched them once with HEADED=1
