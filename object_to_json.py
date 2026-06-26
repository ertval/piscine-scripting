import json


class User:
    username = 'user'
    email = 'something@mail.com'


def create_new_user(json_str):
    try:
        data = json.loads(json_str)
        if 'username' in data and 'email' in data:
            user = User()
            user.username = data['username']
            user.email = data['email']
            return user
    except json.JSONDecodeError:
        pass
    return User()


def user_to_json(user):
    return json.dumps(user.__dict__)
