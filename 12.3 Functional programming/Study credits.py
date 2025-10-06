

from functools import reduce

class CourseAttempt:
    def __init__(self, course_name: str, grade: int, credits: int):
        self.course_name = course_name
        self.grade = grade
        self.credits = credits

    def __str__(self):
        return f"{self.course_name} ({self.credits} cr) grade {self.grade}"


def sum_of_all_credits(courses: list):
    return reduce(lambda reduced_sum, course: reduced_sum + course.credits, courses, 0)

def sum_of_passed_credits(courses: list):
    return reduce(lambda reduced_sum, course: reduced_sum + course.credits, filter(lambda course: course.grade > 0, courses), 0)

def average(courses: list):
    # Initial method
    # return reduce(lambda avg, course: avg + course.grade / len(list(filter(lambda course: course.grade > 1, courses))), list(filter(lambda course: course.grade > 1, courses)), 0)
    # More efficient method
    valid_list = list(filter(lambda course: course.grade > 1, courses))
    return reduce(lambda grades, course: grades + course.grade, valid_list, 0) / len(valid_list)

s1 = CourseAttempt("Introduction to Programming", 5, 5)
s2 = CourseAttempt("Advanced Course in Programming", 0, 4)
s3 = CourseAttempt("Data Structures and Algorithms", 3, 10)
ag = average([s1, s2, s3])
print(ag)