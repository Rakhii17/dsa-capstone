class ProfileManager:
    def __init__(self):
        self.users = {}

    def add_user(self, user_id, name, interests):
        self.users[user_id] = {
            "name": name,
            "interests": interests
        }

    def get_profile(self, user_id):
        return self.users.get(user_id)

    def update_profile(self, user_id, name=None, interests=None):
        if user_id in self.users:
            if name:
                self.users[user_id]["name"] = name

            if interests:
                self.users[user_id]["interests"] = interests

    def display_profiles(self):
        for user_id, data in self.users.items():
            print(user_id, ":", data)