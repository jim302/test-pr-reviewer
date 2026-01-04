def calculate_total(items):
    total = 0
    for item in items:
        total = total + item['price']
    return total

def get_user(id):
    # TODO: add error handling
    users = {"1": "Alice", "2": "Bob"}
    return users[id]
