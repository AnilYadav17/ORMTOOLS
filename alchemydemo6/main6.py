from sqlalchemy import select
from db.db_config import engine,Base,sessionlocal
from model.student import Student
from model.course import Course

# ================= 1. Create Tables =================
def create_tables():
    Base.metadata.create_all(engine)
    print("Tables created successfully")

create_tables()


# ================= 2. Create Courses =================
def create_courses():
    session = sessionlocal()
    c1 = Course(course_name="Python FullStack", course_fee=25000)
    c2 = Course(course_name="Data Science", course_fee=30000)
    c3 = Course(course_name="Java Development", course_fee=20000)
    session.add_all([c1, c2, c3])
    session.commit()
    session.close()
    print("Courses created successfully")

# create_courses()


# ================= 3. Create Student with Enrolled Courses =================
def create_student_with_courses():
    session = sessionlocal()
    c1 = session.get(Course, 1)
    c2 = session.get(Course, 2)

    s1 = Student(student_name="Anil", student_email="anil@gmail.com")
    if c1:
        s1.courses.append(c1)
    if c2:
        s1.courses.append(c2)

    session.add(s1)
    session.commit()
    session.close()
    print("Student created and enrolled in courses successfully")

# create_student_with_courses()


# ================= 4. Enroll Existing Student into Existing Course =================
def enroll_student_in_course(student_id, course_id):
    session = sessionlocal()
    student = session.get(Student, student_id)
    course = session.get(Course, course_id)

    if student and course:
        student.courses.append(course)
        session.commit()
        print(f"Student {student.student_name} enrolled in {course.course_name}")
    else:
        print("Student or Course not found")

    session.close()

# enroll_student_in_course(1, 3)


# ================= 5. Get All Students with Their Courses =================
def get_all_students():
    session = sessionlocal()
    stmt = select(Student)
    result = session.execute(stmt)
    students = result.scalars().all()
    for s in students:
        print("Student ID    :", s.student_id)
        print("Student Name  :", s.student_name)
        print("Student Email :", s.student_email)
        print("Courses       :", [c.course_name for c in s.courses])
        print()
    session.close()

# get_all_students()


# ================= 6. Get Course with All Enrolled Students =================
def get_course_students(course_id):
    session = sessionlocal()
    course = session.get(Course, course_id)
    if course:
        print("Course ID   :", course.course_id)
        print("Course Name :", course.course_name)
        print("Course Fee  :", course.course_fee)
        print("Enrolled Students:")
        for s in course.students:
            print(f"  - ID: {s.student_id}, Name: {s.student_name}, Email: {s.student_email}")
        print()
    else:
        print(f"Course with ID {course_id} not found")
    session.close()

# get_course_students(1)


# ================= 7. Remove Course from Student =================
def remove_course_from_student(student_id, course_id):
    session = sessionlocal()
    student = session.get(Student, student_id)
    course = session.get(Course, course_id)

    if student and course and course in student.courses:
        student.courses.remove(course)
        session.commit()
        print(f"Removed course {course.course_name} from student {student.student_name}")
    else:
        print("Student or Course not found, or student not enrolled in this course")

    session.close()

# remove_course_from_student(1, 2)
