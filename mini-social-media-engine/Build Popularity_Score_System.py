# Build Popularity Score System
import json

with open("data1.json", "r") as f:

    data = json.load(f)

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

accounts = []

for user in data:

    bio = user["bio"].lower()

    # Skill bonus
    skill_bonus = 0

    for skill in skills:

        if skill in bio:

            skill_bonus += 5

    # Popularity score
    popularity_score = (

        user["no_of_follower"] / 1000 +

        user["no_of_posts"] / 10 +

        skill_bonus
    )

    accounts.append({

        "username": user["username"],
        "score": round(popularity_score, 2),
        "followers": user["no_of_follower"]
    })

# Sort accounts
accounts = sorted(

    accounts,

    key=lambda x: x["score"],

    reverse=True
)

# Print top accounts
print("\nTop Popular Accounts:\n")

for user in accounts[:10]:

    print(

        f"{user['username']} "

        f"--> Score: {user['score']} "

        f"| Followers: {user['followers']}"
    )