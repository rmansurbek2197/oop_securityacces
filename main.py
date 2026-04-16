class User:
    def __init__(self, uid, role):
        self.uid = uid
        self.role = role


class AccessControl:
    def __init__(self):
        self.permissions = {
            "admin": ["read", "write", "delete"],
            "user": ["read"],
            "guest": []
        }

    def check(self, user, action):
        return action in self.permissions.get(user.role, [])
