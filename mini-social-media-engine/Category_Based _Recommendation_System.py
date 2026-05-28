# Category-Based Recommendation System
import json

with open("data1.json", "r") as f:

    data = json.load(f)

# Categories and keywords
categories = {

    "AI": [
        "ai",
        "ml",
        "machine learning",
        "data science"
    ],

    "Web Development": [
        "react",
        "frontend",
        "backend",
        "mern",
        "javascript"
    ],

    "Cloud": [
        "aws",
        "docker",
        "devops",
        "cloud"
    ],

    "Mobile Development": [
        "flutter",
        "android",
        "ios"
    ]
}


def recommend_by_category(category):

    if category not in categories:

        print("Category not found")
        return

    keywords = categories[category]

    recommendations = []

    for user in data:

        text = (
            user["bio"] +
            user["type_of_page"]
        ).lower()

        score = 0

        # Check category keywords
        for keyword in keywords:

            if keyword.lower() in text:

                score += 1

        # Add matching users
        if score > 0:

            recommendations.append({

                "username": user["username"],
                "followers": user["no_of_follower"],
                "score": score
            })

    # Sort recommendations
    recommendations = sorted(

        recommendations,

        key=lambda x: (
            x["score"],
            x["followers"]
        ),

        reverse=True
    )

    # Print results
    print(f"\nTop {category} Recommendations:\n")

    for user in recommendations[:5]:

        print(
            f"{user['username']} "
            f"--> Score: {user['score']} "
            f"| Followers: {user['followers']}"
        )


# User input
a = input(
    "Enter category "
    "(AI/Web Development/Cloud/Mobile Development): "
)

recommend_by_category(a)