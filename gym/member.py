import math


class Member:
    def __init__(self, name, age, weight, height, sessions):

        # Input Validation
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Name cannot be empty")

        if not isinstance(age, int) or isinstance(age, bool):
            raise TypeError("Age must be an integer")

        if age <= 0:
            raise ValueError("Age must be greater than zero")

        if not isinstance(weight, (int, float)) or isinstance(weight, bool):
            raise TypeError("Weight must be a number")

        if not math.isfinite(weight) or weight <= 0:
            raise ValueError("Weight must be a positive finite number")

        if not isinstance(height, (int, float)) or isinstance(height, bool):
            raise TypeError("Height must be a number")

        if not math.isfinite(height) or height <= 0:
            raise ValueError("Height must be a positive finite number")

        if not isinstance(sessions, int) or isinstance(sessions, bool):
            raise TypeError("Sessions must be an integer")

        if sessions < 0:
            raise ValueError("Sessions cannot be negative")

        self.name = name.strip()
        self.age = age
        self.weight = weight
        self.height = height
        self.sessions = sessions
        self.attended_sessions = 0

    def display_info(self):
        print("\n===== MEMBER INFORMATION =====")
        print(f"Name     : {self.name}")
        print(f"Age      : {self.age}")
        print(f"Weight   : {self.weight} kg")
        print(f"Height   : {self.height} m")
        print(f"Sessions : {self.sessions}")
        print(f"Attended : {self.attended_sessions}")
        print("==============================")

    def calculate_bmi(self):
        bmi = self.weight / (self.height**2)
        return round(bmi, 2)

    def get_bmi_status(self):
        bmi = self.calculate_bmi()

        if bmi < 18.5:
            return "Underweight"
        elif bmi < 25:
            return "Normal Weight"
        elif bmi < 30:
            return "Overweight"
        else:
            return "Obese"

    def attend_session(self):
        if self.sessions <= 0:
            raise ValueError("You don't have enough sessions")

        self.sessions -= 1
        self.attended_sessions += 1

        print("Session attended successfully!")
        print(f"Remaining sessions: {self.sessions}")
        print(f"Attended sessions: {self.attended_sessions}")

    def add_sessions(self, new_session):
        if not isinstance(new_session, int) or isinstance(new_session, bool):
            raise TypeError("Session count must be an integer")

        if new_session <= 0:
            raise ValueError("Sessions must be greater than zero")

        self.sessions += new_session
        return self.sessions

    def update_weight(self, new_weight):
        if not isinstance(new_weight, (int, float)) or isinstance(new_weight, bool):
            raise TypeError("Weight must be a number")

        if not math.isfinite(new_weight) or new_weight <= 0:
            raise ValueError("Weight must be positive and finite")

        self.weight = new_weight
        return self.weight

    def is_eligible_for_training(self):
        return self.age >= 18

    def display_bmi_report(self):
        print("\n===== BMI REPORT =====")
        print(f"Member : {self.name}")
        print(f"BMI    : {self.calculate_bmi()}")
        print(f"Status : {self.get_bmi_status()}")
        print("======================")

    # New Methods

    def calculate_membership_cost(self):
        price_per_session = 150000
        total_cost = self.sessions * price_per_session
        return total_cost

    def get_training_level(self):
        if self.age < 18:
            return "Junior"
        elif self.age <= 40:
            return "Adult"
        else:
            return "Senior"

    def get_total_attended_sessions(self):
        return self.attended_sessions

    def __str__(self):
        return (
            f"Member: {self.name} | "
            f"Age: {self.age} | "
            f"BMI: {self.calculate_bmi()} | "
            f"Level: {self.get_training_level()} | "
            f"Remaining Sessions: {self.sessions}"
        )


# Testing

if __name__ == "__main__":
    member1 = Member("Milad", 36, 75, 1.78, 12)
    member2 = Member("Ali", 28, 82, 1.80, 8)

    member1.display_info()

    print("\nBMI:", member1.calculate_bmi())
    print("BMI Status:", member1.get_bmi_status())

    member1.attend_session()
    member1.add_sessions(5)

    member1.update_weight(73)

    print("\nTraining Level:", member1.get_training_level())
    print("Training Eligibility:", member1.is_eligible_for_training())

    print("Membership Cost:", member1.calculate_membership_cost())
    print("Total Attended:", member1.get_total_attended_sessions())

    print("\n", member1)

    print("\nMember 2:")
    print(member2)
