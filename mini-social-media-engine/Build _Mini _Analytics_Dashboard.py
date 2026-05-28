# Build Mini Analytics Dashboard

import json

with open("data1.json", "r") as f:

    data = json.load(f)

# -------------------------------
# TOTAL ACCOUNTS
# -------------------------------

total_accounts = len(data)

# -------------------------------
# AVERAGE FOLLOWERS
# -------------------------------

total_followers = 0

for user in data:

    total_followers += user["no_of_follower"]

average_followers = (
    total_followers / total_accounts
)

# -------------------------------
# TOP CREATOR
# -------------------------------

maximum = 0
top_creator = ""

for user in data:

    if user["no_of_follower"] > maximum:

        maximum = user["no_of_follower"]
        top_creator = user["username"]

# -------------------------------
# MOST COMMON PAGE TYPE
# -------------------------------

page_frequency = {}

for user in data:

    page_type = user["type_of_page"]

    page_frequency[page_type] = (

        page_frequency.get(page_type, 0) + 1
    )

most_common_page = ""
max_page = 0

for key, value in page_frequency.items():

    if value > max_page:

        max_page = value
        most_common_page = key

# -------------------------------
# MOST COMMON SKILL
# -------------------------------

skills = [
    "python",
    "ai",
    "ml",
    "react",
    "aws",
    "docker",
    "devops",
    "flutter",
    "mern",
    "cloud"
]

skill_count = {}

for user in data:

    bio = user["bio"].lower()

    for skill in skills:

        if skill in bio:

            skill_count[skill] = (
                skill_count.get(skill, 0) + 1
            )

most_common_skill = ""
max_skill = 0

for key, value in skill_count.items():

    if value > max_skill:

        max_skill = value
        most_common_skill = key

# -------------------------------
# DASHBOARD OUTPUT
# -------------------------------

print("\n========== ANALYTICS DASHBOARD ==========\n")

print(f"Total Accounts --> {total_accounts}")

print(
    f"Average Followers --> "
    f"{round(average_followers, 2)}"
)

print(
    f"Top Creator --> "
    f"{top_creator} ({maximum} followers)"
)

print(
    f"Most Common Page Type --> "
    f"{most_common_page} ({max_page})"
)

print(
    f"Most Common Skill --> "
    f"{most_common_skill} ({max_skill})"
)

print("\n=========================================\n")