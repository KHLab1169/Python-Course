"""Hidden tests for exercise A4.Pc, "Persistence".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('save then load gives an equal library')
def test_save_then_load_gives_an_equal_library():
    from datetime import date, timedelta
    lib = Library()
    lib.add_book(Book('b1', 'Dune', 'Herbert'))
    lib.add_book(Book('b2', 'Emma', 'Austen'))
    lib.add_member(Member('m1', 'Noor'))
    lib.checkout('b1', 'm1', date(2026, 10, 1))
    lib.save('library.json')
    back = Library.load('library.json')
    assert back == lib, 'The loaded library should equal the saved one (books, members and loans)'


@case('the file is valid JSON with dates as text')
def test_the_file_is_valid_json_with_dates_as_text():
    from datetime import date, timedelta
    import json
    lib = Library()
    lib.add_book(Book('b1', 'Dune', 'Herbert'))
    lib.add_member(Member('m1', 'Noor'))
    lib.checkout('b1', 'm1', date(2026, 10, 1))
    lib.save('lib.json')
    data = json.loads(open('lib.json', encoding='utf-8').read())
    assert '2026-10-01' in json.dumps(data), 'Dates should be saved as ISO text such as 2026-10-01'
