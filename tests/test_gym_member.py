import pytest

from gym.gym_manager import GymManager
from gym.member import Member


def test_add_member():
    gym = GymManager()
    member = Member("Milad", 36, 75, 1.78, 12)

    gym.add_member(member)

    assert gym.get_total_members() == 1


def test_find_member():
    gym = GymManager()
    member = Member("Milad", 36, 75, 1.78, 12)

    gym.add_member(member)

    result = gym.find_member("Milad")

    assert result is member


def test_remove_member():
    gym = GymManager()
    member = Member("Milad", 36, 75, 1.78, 12)

    gym.add_member(member)
    gym.remove_member("Milad")

    assert gym.get_total_members() == 0


def test_member_not_found():
    gym = GymManager()

    assert gym.find_member("Unknown") is None


def test_duplicate_member():
    gym = GymManager()

    member1 = Member("Milad", 36, 75, 1.78, 12)
    member2 = Member("Milad", 28, 82, 1.80, 8)

    gym.add_member(member1)

    with pytest.raises(ValueError):
        gym.add_member(member2)
