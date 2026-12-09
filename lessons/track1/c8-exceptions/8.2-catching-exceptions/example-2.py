data = {"apples": "12", "pears": "lots", "plums": "0"}

def per_box(item, boxes):
    try:
        count = int(data[item])
        return count / boxes
    except KeyError:
        return f"no data for {item}"
    except ValueError as error:
        return f"bad number for {item} ({error})"
    except ZeroDivisionError:
        return "cannot split into zero boxes"

print(per_box("apples", 4))
print(per_box("kiwis", 4))
print(per_box("pears", 4))
print(per_box("plums", 0))