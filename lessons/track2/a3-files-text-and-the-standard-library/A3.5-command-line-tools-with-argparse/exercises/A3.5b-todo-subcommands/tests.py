"""Hidden tests for exercise A3.5b, "Todo subcommands".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('add saves to todo.json')
def test_add_saves_to_todo_json():
    import json
    main(['add', 'Buy', 'milk'])
    data = json.load(open('todo.json'))
    assert 'Buy milk' in json.dumps(data), 'add should save the task text in todo.json'


@case('list shows tasks')
def test_list_shows_tasks():
    main(['add', 'Read', 'docs'])
    main(['add', 'Write', 'tests'])
    _, p = capture(main, ['list'])
    assert 'Read docs' in p and 'Write tests' in p and p.index('Read docs') < p.index('Write tests'), 'list should show both tasks in order'


@case('done marks a task')
def test_done_marks_a_task():
    import json
    main(['add', 'One'])
    main(['add', 'Two'])
    main(['done', '2'])
    data = json.load(open('todo.json'))
    flat = json.dumps(data).lower()
    assert 'true' in flat, 'done 2 should mark the second task as done in todo.json'
    _, p = capture(main, ['list'])
    assert 'One' in p and 'Two' in p, 'Finished tasks still appear in the list'
