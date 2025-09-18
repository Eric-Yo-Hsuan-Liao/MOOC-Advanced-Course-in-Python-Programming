

class Course:
    def __init__(self, name: str, grade: str, credits: str):
        self.course_name = name
        self.c_grade = grade
        self.c_credits = credits
    
    def name(self):
        return self.course_name
    
    def grade(self):
        return self.c_grade
    
    def credits(self):
        return self.c_credits

    def update_info(self, grade: str, credits: str):
        self.c_grade = grade
        self.c_credits = credits


class CourseRecords:
    def __init__(self):
        self.__courses = {}
    
    def add_course(self, name: str, grade: str, credits: str):
        if not name in self.__courses:
            self.__courses[name] = Course(name, grade, credits)
        else:
            if int(grade) > int(self.__courses[name].grade()):
                self.__courses[name].update_info(grade, credits)

    def lookup_course(self, name: str):
        if not name in self.__courses:
            print("no entry for this course")
            return
        else:
            print(f'{name} ({self.__courses[name].credits()} cr) grade {self.__courses[name].grade()}')
    
    def statistics(self):
        total_courses = len(self.__courses)
        total_credits = 0
        total_grade = 0
        grade_5 = 0
        grade_4 = 0
        grade_3 = 0
        grade_2 = 0
        grade_1 = 0
        for name, details in self.__courses.items():
            total_credits += int(details.credits())
            total_grade += int(details.grade())
            if details.grade() == '5':
                grade_5 += 1
            elif details.grade() == '4':
                grade_4 += 1
            elif details.grade() == '3':
                grade_3 += 1
            elif details.grade() == '2':
                grade_2 += 1
            elif details.grade() == '1':
                grade_1 += 1
        average = total_grade / total_courses
        print(f'{total_courses} completed courses, a total of {total_credits} credits')
        print(f'mean {average}')
        print('grade distribution')
        print('5: ', 'x' * grade_5)
        print('4: ', 'x' * grade_4)
        print('3: ', 'x' * grade_3)
        print('2: ', 'x' * grade_2)
        print('1: ', 'x' * grade_1)

class CourseRecordsApplication:
    def __init__(self):
        self.__course_records = CourseRecords()
    
    def add_entry(self):
        name = input("course: ")
        grade = input("grade: ")
        credits = input("credits: ")
        self.__course_records.add_course(name, grade, credits)

    def course_data(self):
        name = input("course: ")
        self.__course_records.lookup_course(name)
    
    def stats(self):
        self.__course_records.statistics()

    def help(self):
        print("1 add course")
        print("2 get course data")
        print("3 statistics")
        print("0 exit")
    

    def execute(self):
        self.help()
        while True:
            print("")
            command = input("command: ")
            if command == "0":
                break
            elif command == "1":
                self.add_entry()
            elif command == "2":
                self.course_data()
            elif command == "3":
                self.stats()
            else:
                self.help()

app = CourseRecordsApplication()
app.execute()

        