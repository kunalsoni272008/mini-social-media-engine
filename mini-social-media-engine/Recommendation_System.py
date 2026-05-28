# Recommendation System


import json

with open("data1.json", "r") as f:

    data = json.load(f)


def recommend(keyword):

    keyword = keyword.lower()

    recommendations = []

    for user in data:

        score = 0

        text = (
            user["username"] +
            user["bio"] +
            user["type_of_page"]
        ).lower()

        # Increase score if keyword found
        if keyword in text:

            score += 10

        # Bonus score for high followers
        score += user["no_of_follower"] // 1000

        # Add matching users
        if score > 0:

            recommendations.append({
                "username": user["username"],
                "followers": user["no_of_follower"],
                "score": score
            })

    # Sort by score
    recommendations = sorted(
        recommendations,
        key=lambda x: x["score"],
        reverse=True
    )

    # Print top recommendations
    print(f"\nTop Recommendations for '{keyword}':\n")

    for user in recommendations[:5]:

        print(
            f"{user['username']} "
            f"--> Followers: {user['followers']} "
            f"| Score: {user['score']}"
        )


# User input
a = input("Enter keyword for recommendation: ")

recommend(a)