import logging, sys, traceback

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s", stream=sys.stdout)
log = logging.getLogger("payroll")

def hourly_rate(staff):
    return staff["pay"] / staff["hours"]

def payroll(team):
    rates = {}
    for person in team:
        try:
            rates[person["name"]] = round(hourly_rate(person), 2)
        except ZeroDivisionError:
            log.warning("skipping %s: no hours recorded", person["name"])
    log.info("computed %d of %d rates", len(rates), len(team))
    return rates

team = [{"name": "Ada", "pay": 900, "hours": 30}, {"name": "Grace", "pay": 0, "hours": 0}]
print(payroll(team))

try:
    payroll([{"name": "Linus", "pay": 500}])
except KeyError:
    last = traceback.extract_tb(sys.exc_info()[2])[-1]
    print(f"KeyError raised in {last.name}(), on the line: {last.line}")
