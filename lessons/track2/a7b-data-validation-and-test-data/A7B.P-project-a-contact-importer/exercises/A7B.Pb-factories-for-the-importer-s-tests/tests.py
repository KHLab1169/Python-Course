"""Hidden tests for exercise A7B.Pb, "Factories for the importer's tests".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Factory rows import cleanly')
def test_factory_rows_import_cleanly():
    rows = [make_row() for _ in range(5)]
    assert all(set(r) == {"name", "email", "phone"} and all(isinstance(v, str) for v in r.values()) for r in rows), f"make_row() should give dicts of strings with name, email and phone, got {rows[0]}"
    contacts, errors = import_contacts(to_csv(rows))
    assert errors == [] and len(contacts) == 5, f"five factory rows should import as five contacts with no errors, got {len(contacts)} contacts and {errors}"


@case('Overrides, and unknown names are refused')
def test_overrides__and_unknown_names_are_refused():
    contacts, errors = import_contacts(to_csv([make_row(name="Ana", phone=""), make_row(email="x@y.com"), make_row(email=" X@Y.com ")]))
    assert contacts[0].name == "Ana" and contacts[0].phone == "", f"overrides should be used, got {contacts[0]}"
    assert errors == ["row 4: email: duplicate of row 3"], f"the two overridden emails should be duplicates, got {errors}"
    try:
        make_row(emial="x@y.com")
    except TypeError as error:
        assert "emial" in str(error), f"the TypeError should name 'emial', got {str(error)!r}"
    else:
        raise AssertionError("make_row(emial=...) should raise TypeError")


@case('to_csv quotes awkward values')
def test_to_csv_quotes_awkward_values():
    awkward = ["Lima, Ana", 'Sam "the man" Smith', "Line\nbreak"]
    contacts, errors = import_contacts(to_csv([make_row(name=n) for n in awkward]))
    assert errors == [], f"got errors {errors}"
    assert [c.name for c in contacts] == awkward, f"names should survive to_csv exactly, got {[c.name for c in contacts]}"


@case('Columns can be chosen, extra keys left out')
def test_columns_can_be_chosen__extra_keys_left_out():
    text = to_csv([make_row()], columns=("email", "name"))
    assert text.splitlines()[0] == "email,name", f"the header should be 'email,name', got {text.splitlines()[0]!r}"
    try:
        import_contacts(text)
    except ValueError as error:
        assert str(error) == "header: missing column phone"
    else:
        raise AssertionError("a file without a phone column should make import_contacts raise")
    row = make_row()
    row["notes"] = "vip"
    assert "vip" not in to_csv([row]), "keys that aren't in columns should be left out"
