"""Hidden tests for exercise A3.2a, "CSV to JSON".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Writes a JSON list', setup="open('books.csv', 'w').write('title,year,price\\nDune,1965,12.99\\nNeuromancer,1984,9.5\\nUntitled,,\\n')")
def test_writes_a_json_list():
    import json
    csv_to_json('books.csv', 'books.json')
    data = json.load(open('books.json'))
    assert isinstance(data, list) and len(data) == 3 and data[0]['title'] == 'Dune', 'books.json should hold a list of 3 objects, the first titled Dune'


@case('Numbers become numbers', setup="open('books.csv', 'w').write('title,year,price\\nDune,1965,12.99\\nNeuromancer,1984,9.5\\nUntitled,,\\n')")
def test_numbers_become_numbers():
    import json
    csv_to_json('books.csv', 'books.json')
    d = json.load(open('books.json'))[0]
    assert d['year'] == 1965 and isinstance(d['year'], int), 'year 1965 should be the number 1965, not text'
    assert d['price'] == 12.99, 'price 12.99 should be a number'


@case('Empty cells stay empty', setup="open('books.csv', 'w').write('title,year,price\\nDune,1965,12.99\\nNeuromancer,1984,9.5\\nUntitled,,\\n')")
def test_empty_cells_stay_empty():
    import json
    csv_to_json('books.csv', 'books.json')
    d = json.load(open('books.json'))[2]
    assert d['year'] in ('', None), 'An empty cell should stay empty, not crash the conversion'
