def recommend_friends(user_id, profiles):
    user_interests = profiles[user_id]["interests"]

    suggestions = []

    for other_user, data in profiles.items():
        if other_user != user_id:
            common = len(
                set(user_interests).intersection(data["interests"])
            )

            suggestions.append((other_user, common))

    suggestions.sort(key=lambda x: x[1], reverse=True)

    return suggestions