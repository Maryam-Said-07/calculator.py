# OOP Assignment by Maryam 

# -------------------------------
# Activity 1: Classroom Class
# -------------------------------

class Classroom:
    def __init__(self, name, subject, capacity, enrolled):
        self.name = name
        self.subject = subject
        self.capacity = capacity
        self.enrolled = enrolled

    def display_info(self):
        print(f"{self.name} - {self.subject} | Capacity: {self.capacity} | Enrolled: {self.enrolled}")

    def enroll_student(self, number):
        if self.enrolled + number <= self.capacity:
            self.enrolled += number
            print(f"{number} student(s) enrolled in {self.name}. Total now: {self.enrolled}")
        else:
            print(f"Cannot enroll {number} student(s). Not enough space in {self.name}.")

# Inherited class to show polymorphism
class LabClassroom(Classroom):
    def display_info(self):
        print(f"🔬 Lab: {self.name} - {self.subject} | Capacity: {self.capacity} | Enrolled: {self.enrolled}")

# Testing Activity 1
print("----- Classroom Info -----")
room1 = Classroom("Room A", "Mathematics", 40, 35)
lab1 = LabClassroom("Lab B", "Computer Science", 25, 20)

room1.display_info()
lab1.display_info()
lab1.enroll_student(3)

# -------------------------------
#  Activity 2: Polymorphism
# -------------------------------

class Vehicle:
    def move(self):
        print("Moving...")

class Car(Vehicle):
    def move(self):
        print("🚗 Driving")

class Plane(Vehicle):
    def move(self):
        print("✈️ Flying")

class Boat(Vehicle):
    def move(self):
        print("🛥️ Sailing")

# Testing Activity 2
print("\n----- Vehicle Movements -----")
vehicles = [Car(), Plane(), Boat()]
for v in vehicles:
    v.move()

