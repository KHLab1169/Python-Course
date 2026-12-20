"""Hidden tests for exercise A7B.Pa, "Import the CSV".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Valid rows are normalized into contacts')
def test_valid_rows_are_normalized_into_contacts():
    def csv_of(*rows, header="name,email,phone"):
        return "\n".join([header, *rows]) + "\n"

    contacts, errors = import_contacts(" Email , NAME,phone,notes\n Ana@Example.COM ,Ana Lima,+1 (555) 010-2000,vip\nbob@example.org,Bob,,\n")
    assert errors == [], f"these rows are valid, but import_contacts reported {errors}"
    want = [Contact("Ana Lima", "ana@example.com", "15550102000"), Contact("Bob", "bob@example.org", "")]
    assert contacts == want, f"expected {want}, got {contacts}"


@case('Bad rows are reported by row and field, good rows kept')
def test_bad_rows_are_reported_by_row_and_field__good_rows_kept():
    def csv_of(*rows, header="name,email,phone"):
        return "\n".join([header, *rows]) + "\n"

    text = csv_of("Ana,ana@example.com,5550102", ",bob@example,12", "Cy,cy@example.com,555-CALL-NOW", "Di,di@example.com,")
    contacts, errors = import_contacts(text)
    want = ["row 3: name: must not be empty", "row 3: email: not a valid address: 'bob@example'", "row 3: phone: must have 7 to 15 digits: '12'", "row 4: phone: must have 7 to 15 digits: '555-CALL-NOW'"]
    assert errors == want, f"expected {want}, got {errors}"
    assert [c.name for c in contacts] == ["Ana", "Di"], f"the good rows (Ana, Di) should still be imported, got {[c.name for c in contacts]}"


@case('Duplicates point to the first row')
def test_duplicates_point_to_the_first_row():
    def csv_of(*rows, header="name,email,phone"):
        return "\n".join([header, *rows]) + "\n"

    text = csv_of("Ana,ana@example.com,", "Bad,ana@example.com,1", "Ana again, ANA@example.com ,", "Bob,bob@example.com,")
    contacts, errors = import_contacts(text)
    want = ["row 3: phone: must have 7 to 15 digits: '1'", "row 4: email: duplicate of row 2"]
    assert errors == want, f"expected {want}, got {errors}"
    assert [c.name for c in contacts] == ["Ana", "Bob"], f"got {[c.name for c in contacts]}"


@case('A missing column raises, and short rows are handled')
def test_a_missing_column_raises__and_short_rows_are_handled():
    def csv_of(*rows, header="name,email,phone"):
        return "\n".join([header, *rows]) + "\n"

    for header, missing in [("name,phone", "email"), ("phone", "name, email")]:
        try:
            import_contacts(header + "\nx,y\n")
        except ValueError as error:
            assert str(error) == f"header: missing column {missing}", f"expected 'header: missing column {missing}', got {str(error)!r}"
        else:
            raise AssertionError(f"a header of {header!r} should raise ValueError")
    contacts, errors = import_contacts(csv_of("Ana,ana@example.com"))
    assert contacts == [Contact("Ana", "ana@example.com", "")] and errors == [], f"a row without a phone value should import with phone '', got {contacts} {errors}"
