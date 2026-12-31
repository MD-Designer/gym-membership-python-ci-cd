from .member import Member


class GymManager:
    def __init__(self):
        self.members = []

    def add_member(self, member):
        if not isinstance(member, Member):
            raise ValueError("Only Member object can be added")

        existung_member = self.find_member(member.name)

        if existung_member:
            raise ValueError("Member already exists")

        self.members.append(member)
        return member

    def remove_member(self, name):
        member = self.find_member(name)

        if member is None:
            raise ValueError(f"Member '{name}' not found")

        self.members.remove(member)
        return member

    def find_member(self, name):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Name cannot be empty")

        for member in self.members:
            if member.name.lower() == name.strip().lower():
                return member

        return None

    def display_members(self):
        if not self.members:
            print("No members registered.")

        print(
            "\n========================== GYM MEMBERS ==============================="
        )

        for index, member in enumerate(self.members, start=1):
            print(f"\nMember *{index}")
            print(member)

        print("\n====================================================")

    def get_total_members(self):
        return len(self.members)
