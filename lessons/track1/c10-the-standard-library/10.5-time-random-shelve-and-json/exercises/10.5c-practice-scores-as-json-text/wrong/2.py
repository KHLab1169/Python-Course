import json
def scores_to_json(scores):
    return json.dumps(scores, indent=2, sort_keys=True)
def scores_from_json(text):
    return json.loads(text)
