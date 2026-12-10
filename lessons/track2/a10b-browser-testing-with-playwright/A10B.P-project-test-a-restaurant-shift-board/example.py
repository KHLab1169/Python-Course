# shiftboard.py: run it with  python shiftboard.py  and open http://127.0.0.1:5000
# shiftboard.py: a tiny restaurant scheduling app, the system under test.
from decimal import ROUND_DOWN, Decimal, InvalidOperation

from flask import Flask, jsonify, render_template_string, request

app = Flask(__name__)
DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
SHIFTS = []   # {"employee", "day", "start", "end"}; reset by tests


def minutes(hhmm):
    h, m = hhmm.split(":")
    return int(h) * 60 + int(m)


def hours(shift):
    return Decimal(minutes(shift["end"]) - minutes(shift["start"])) / 60


def problem(shift):
    """Return (status, message) for a bad shift, or None when it can be saved."""
    if not shift["employee"].strip():
        return 400, "Employee is required."
    if shift["day"] not in DAYS:
        return 400, "Day must be one of " + ", ".join(DAYS) + "."
    try:
        start, end = minutes(shift["start"]), minutes(shift["end"])
    except (ValueError, AttributeError):
        return 400, "Times must look like 09:00."
    if end <= start:
        return 400, "A shift must end after it starts."
    for s in SHIFTS:
        if s["employee"] == shift["employee"] and s["day"] == shift["day"] \
                and start < minutes(s["end"]) and minutes(s["start"]) < end:
            return 409, f"{shift['employee']} already works then."
    return None


def split_tips(total):
    """Share total among employees by hours worked, to the cent, summing exactly to total."""
    by_person = {}
    for s in SHIFTS:
        by_person[s["employee"]] = by_person.get(s["employee"], Decimal(0)) + hours(s)
    all_hours = sum(by_person.values())
    if not all_hours:
        return {}
    cents = int(total * 100)
    raw = {p: Decimal(cents) * h / all_hours for p, h in by_person.items()}
    shares = {p: int(r.to_integral_value(ROUND_DOWN)) for p, r in raw.items()}
    left = cents - sum(shares.values())
    # largest remainder: the leftover cents go to whoever was rounded down the most
    for p in sorted(raw, key=lambda p: raw[p] - shares[p], reverse=True)[:left]:
        shares[p] += 1
    return {p: f"{Decimal(c) / 100:.2f}" for p, c in shares.items()}


def read_total(text):
    try:
        total = Decimal(text)
    except (InvalidOperation, TypeError):
        return None
    return total if total >= 0 and total == total.quantize(Decimal("0.01")) else None


PAGE = """<!doctype html>
<title>Shift board</title>
<h1>Shift board</h1>
<form method="post" action="/" aria-label="Add a shift">
  <label>Employee <input name="employee"></label>
  <label>Day <select name="day">{% for d in days %}<option>{{ d }}</option>{% endfor %}</select></label>
  <label>Start <input name="start" type="time"></label>
  <label>End <input name="end" type="time"></label>
  <button>Add shift</button>
</form>
{% if error %}<p role="alert">{{ error }}</p>{% endif %}
<table aria-label="Schedule">
  <tr><th>Employee</th><th>Day</th><th>Start</th><th>End</th></tr>
  {% for s in shifts %}<tr><td>{{ s.employee }}</td><td>{{ s.day }}</td><td>{{ s.start }}</td><td>{{ s.end }}</td></tr>{% endfor %}
</table>
<form method="get" action="/tips" aria-label="Split tips">
  <label>Tips to share <input name="total"></label>
  <button>Split tips</button>
</form>
{% if shares %}<table aria-label="Tip split">
  <tr><th>Employee</th><th>Share</th></tr>
  {% for p, amount in shares.items() %}<tr><td>{{ p }}</td><td>{{ amount }}</td></tr>{% endfor %}
</table>{% endif %}"""


def page(error=None, shares=None):
    return render_template_string(PAGE, days=DAYS, shifts=SHIFTS, error=error, shares=shares)


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "GET":
        return page()
    shift = {k: request.form.get(k, "") for k in ("employee", "day", "start", "end")}
    bad = problem(shift)
    if bad:
        return page(error=bad[1]), bad[0]
    SHIFTS.append({**shift, "employee": shift["employee"].strip()})
    return page()


@app.get("/tips")
def tips_page():
    total = read_total(request.args.get("total"))
    if total is None:
        return page(error="Tips must be an amount like 120.50."), 400
    return page(shares=split_tips(total))


@app.get("/api/shifts")
def list_shifts():
    return jsonify(SHIFTS)


@app.post("/api/shifts")
def add_shift():
    data = request.get_json(silent=True) or {}
    shift = {k: str(data.get(k, "")) for k in ("employee", "day", "start", "end")}
    bad = problem(shift)
    if bad:
        return jsonify(error=bad[1]), bad[0]
    shift["employee"] = shift["employee"].strip()
    SHIFTS.append(shift)
    return jsonify(shift), 201


@app.delete("/api/shifts")
def clear_shifts():           # test-only reset
    SHIFTS.clear()
    return "", 204


@app.get("/api/tips")
def tips_api():
    total = read_total(request.args.get("total"))
    if total is None:
        return jsonify(error="Tips must be an amount like 120.50."), 400
    return jsonify(shares=split_tips(total))


if __name__ == "__main__":
    app.run(debug=True)
