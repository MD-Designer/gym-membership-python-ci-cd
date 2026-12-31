import pytest

from gym.member import Member


def test_member_creation():
    member = Member("Milad", 36, 75, 1.78, 12)

    assert member.name == "Milad"
    assert member.age == 36
    assert member.sessions == 12


def test_calculate_bmi():
    member = Member("Milad", 36, 75, 1.78, 12)

    assert member.calculate_bmi() == 23.67


def test_bmi_status():
    member = Member("Milad", 36, 75, 1.78, 12)

    assert member.get_bmi_status() == "Normal Weight"


def test_attend_session():
    member = Member("Milad", 36, 75, 1.78, 12)

    member.attend_session()

    assert member.sessions == 11
    assert member.attended_sessions == 1


def test_attend_session_without_sessions():
    member = Member("Milad", 36, 75, 1.78, 0)

    with pytest.raises(ValueError):
        member.attend_session()


def test_add_sessions():
    member = Member("Milad", 36, 75, 1.78, 12)

    member.add_sessions(5)

    assert member.sessions == 17


def test_invalid_age():
    with pytest.raises((ValueError, TypeError)):
        Member("Milad", -5, 75, 1.78, 12)


def test_update_weight():
    member = Member("Milad", 36, 75, 1.78, 12)

    member.update_weight(73)

    assert member.weight == 73
