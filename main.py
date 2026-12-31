from gym.gym_manager import GymManager
from gym.member import Member

gym = GymManager()

member1 = Member("Milad", 36, 75, 1.78, 12)
member2 = Member("Ali", 28, 82, 1.80, 8)
member3 = Member("Reza", 25, 68, 1.72, 15)

gym.add_member(member1)
gym.add_member(member2)
gym.add_member(member3)

gym.display_members()

print("Total Members:", gym.get_total_members())

found_member = gym.find_member("Ali")

if found_member:
    print("\nFound:", found_member)

gym.remove_member("Reza")

print("\nAfter removing Reza:")
gym.display_members()
