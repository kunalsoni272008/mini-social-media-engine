# Suggest Similar Accounts
import json

with open("data1.json", "r") as f:

    data = json.load(f)

# Skills list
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
    "cloud",
    "data"
]


def suggest_similar(username):

    target_user = None

    # Find target account
    for user in data:

        if user["username"].lower() == username.lower():

            target_user = user
            break

    # If account not found
    if not target_user:

        print("User not found")
        return

    target_bio = target_user["bio"].lower()

    recommendations = []

    # Compare with all users
    for user in data:

        if user["username"] == target_user["username"]:

            continue

        bio = user["bio"].lower()

        score = 0

        # Compare skills
        for skill in skills:

            if skill in target_bio and skill in bio:

                score += 1

        # Add recommendation
        if score > 0:

            recommendations.append({

                "username": user["username"],
                "score": score,
                "followers": user["no_of_follower"]
            })

    # Sort by score + followers
    recommendations = sorted(

        recommendations,

        key=lambda x: (
            x["score"],
            x["followers"]
        ),

        reverse=True
    )

    # Print top matches
    print(f"\nAccounts similar to '{username}':\n")

    for user in recommendations[:5]:

        print(
            f"{user['username']} "
            f"--> Similarity Score: {user['score']} "
            f"| Followers: {user['followers']}"
        )


# User input
a = input("Enter username: ")

suggest_similar(a)