def signup_errors(form):
    errors = []
    if "@" not in form.get("email", ""):
        errors.append("email: must contain @")
    if not str(form.get("age", "")).isdigit():
        errors.append("age: must be a whole number")
    if len(form.get("password", "")) < 12:
        errors.append("password: must be at least 12 characters")
    return errors


for problem in signup_errors({"email": "sam.example.com", "age": "twenty", "password": "hunter2"}):
    print(problem)
