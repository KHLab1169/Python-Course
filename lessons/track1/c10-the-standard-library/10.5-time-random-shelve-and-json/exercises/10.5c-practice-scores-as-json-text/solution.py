import json


def scores_to_json(scores):
    return json.dumps(scores, indent=2, sort_keys=True, ensure_ascii=False)


def scores_from_json(text):
    if not text.strip():
        return {}
    return json.loads(text)
