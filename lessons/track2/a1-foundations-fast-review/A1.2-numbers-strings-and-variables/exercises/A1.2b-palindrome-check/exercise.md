# Palindrome check

Return True for 'A man, a plan, a canal: Panama' by normalizing case and ignoring non-alphanumerics. Avoid [::-1] at first, then rewrite with it.

## Hints

- First build a cleaned string: lowercase it and keep only characters where ch.isalnum() is True.
- Without slicing, compare characters from both ends with two positions, left and right, moving toward the middle.
- The slicing version is a single comparison: cleaned == cleaned[::-1].

## Explanation

Normalising first (lowercase, letters and digits only) is what makes the Panama sentence match. The two-pointer version stops at the first mismatch and never builds a reversed copy. s[::-1] is the idiomatic short form: a slice with step -1 walks the string backwards.
