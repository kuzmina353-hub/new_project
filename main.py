import json

class SystemUser:
    def __init__(self, id, username, email, password, surname, name, is_active, address, contacts):
        self.id = id
        self.username = username
        self.email = email
        self.password = password
        self.surname = surname
        self.name = name
        self.is_active = is_active
        self.address = address
        self.contacts = contacts


    def into_dictionary(self):
        return {
            "id": self.id,
            "username": self.username,
            "email": self.email,
            "password": self.password,
            "surname": self.surname,
            "name": self.name,
            "is_active": self.is_active,
            "address": self.address,
            "contacts": self.contacts,
        }


user = SystemUser(
    id = 1,
    username = "jake_stephens",
    email = "jakestephens@example.com",
    password = "jake_s_password",
    surname = "Stephens",
    name = "Jake",
    is_active = True,
    address ={"city": "GreenTown","street": "Green Street",},
    contacts = ["+12345678", "jakestephens@example.com"]
)

with open("sys_user.json", "w") as f:
    json.dump(user.into_dictionary(), f, indent=4)

with open("sys_user.json", "r") as f:
    data = json.load(f)

from_file_user = SystemUser(
    data["id"],
    data["username"],
    data["email"],
    data["password"],
    data["surname"],
    data["name"],
    data["is_active"],
    data["address"],
    data["contacts"]
)

print(from_file_user.into_dictionary())