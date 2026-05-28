# Build Search Engine
import json

with open("data1.json", "r") as f:
    data = json.load(f)


def search(keyword):
    keyword = keyword.lower()
    print(f"\nSearch Results for '{keyword}':\n")
    found = False
    for user in data:
        text = (
            user["username"] +
            user["bio"] +
            user["type_of_page"]
        ).lower()
        if keyword in text:
            print(
                f"{user['username']} "
                f"--> {user['type_of_page']}"
            )
            found = True
    if not found:
        print("No matching accounts found")
# Function call
search("python")