import json
def scores_to_json(scores):
    return json.dumps(scores)
def scores_from_json(text):
    return json.loads(text)
