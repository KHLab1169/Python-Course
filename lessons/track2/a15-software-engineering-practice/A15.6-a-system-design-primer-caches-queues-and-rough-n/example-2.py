from collections import deque

sent, attempts = set(), {}
flaky = {"email-2": 2}                       # fails twice before it works

def send_email(job_id):
    attempts[job_id] = attempts.get(job_id, 0) + 1
    if attempts[job_id] <= flaky.get(job_id, 0):
        raise ConnectionError("mail server busy")
    if job_id in sent:                       # idempotent: a repeat does nothing
        return "already sent"
    sent.add(job_id)
    return "sent"

queue = deque(["email-1", "email-2", "email-3", "email-1"])   # email-1 was queued twice
while queue:
    job = queue.popleft()
    try:
        print(job, "->", send_email(job))
    except ConnectionError as e:
        print(job, "-> failed,", e, "(retry later)")
        queue.append(job)
print("emails actually sent:", len(sent))