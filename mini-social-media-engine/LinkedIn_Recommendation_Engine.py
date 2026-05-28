# Instagram/LinkedIn Recommendation Engine# FINAL RECOMMENDATION ENGINE

import json

with open("data1.json", "r") as f:

    data = json.load(f)

# Skills database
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
    "data science",
    "backend",
    "frontend"
]


def recommend(keyword):

    keyword = keyword.lower()

    recommendations = []

    for user in data:

        text = (

            user["username"] +

            user["bio"] +

            user["type_of_page"]

        ).lower()

        # ---------------------------------
        # RELEVANCE SCORE
        # ---------------------------------

        relevance_score = 0

        # Keyword match
        if keyword in text:

            relevance_score += 10

        # Skill matching
        for skill in skills:

            if skill in text:

                relevance_score += 2

        # ---------------------------------
        # POPULARITY SCORE
        # ---------------------------------

        popularity_score = (

            user["no_of_follower"] / 1000 +

            user["no_of_posts"] / 10
        )

        # ---------------------------------
        # FINAL SCORE
        # ---------------------------------

        final_score = (
            relevance_score +
            popularity_score
        )

        # Store only useful accounts
        if relevance_score > 0:

            recommendations.append({

                "username": user["username"],

                "followers": user["no_of_follower"],

                "posts": user["no_of_posts"],

                "score": round(final_score, 2),

                "type": user["type_of_page"]
            })

    # ---------------------------------
    # SORT RECOMMENDATIONS
    # ---------------------------------

    recommendations = sorted(

        recommendations,

        key=lambda x: x["score"],

        reverse=True
    )

    # ---------------------------------
    # PRINT RESULTS
    # ---------------------------------

    print(
        f"\nTop Recommendations "
        f"for '{keyword}':\n"
    )

    if not recommendations:

        print("No matching accounts found")
        return

    for user in recommendations[:10]:

        print(

            f"{user['username']} "

            f"| Followers: {user['followers']} "

            f"| Posts: {user['posts']} "

            f"| Type: {user['type']} "

            f"| Final Score: {user['score']}"
        )


# USER INPUT
a = input("Enter topic/category: ")

recommend(a)