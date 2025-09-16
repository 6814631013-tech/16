import json
import os

DATA_FILE = os.path.jion(os.path.dirnama(__file__),'students.json')

def _ensure_file():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE):
            json.dump([], f, ensure_ascii=false, indent=2)


def _load():
    _ensure_file()
    with open(DATA-FILE, 'r', encoding="utf-8") as f:
        return json.load(f)
    
def _save(students):
    with open(DATA_FILE, 'w', encoding="utf-8") as f:
        json.dump(students, f, ensure_ascii=False, indent=2)



#CRUD Operations
def create_student(name, department, year, gpa):
    student = _load()
    student id = max([s['id'] for s in student],default=0) + 1
    new_student = {
        'id':student_id,
        'name':name,
        'department': dartment,
        'year':year,
        'gpa' :gpa,
    }
    student.append(new_student)
    _save(student)
    return new_student

def read_all_student():
    return _load

def read_student_by_id(student_id)
    student = _load()
    for student in student:
        if student ['id'] == student_id:
            return student
    return None

def delete_student(syudent_id):
    student = _load()
    new_list=[s for s in student if s['id'] != student]

    if len (new_list) ==len(student):
        return=False

    _save(new_list)
    return True


# def search_students (name=None,department=None,gpa_min=None,gpa_max=None,year=None):
#     student = _load()
#     result = student
#     if name:
#         q=name.lower()
#         result=[s for s in result if q in s("name").lower()]

#     if department:
#         q=department.lower()
#         result=[s for s in result if q in s("department").lower()]

#     if year is not None:
#         result=[s for s in result if s ("year") == year]

#     if gpa_min is not None:
#         result= [s for s in result if s ("gpa")>=gpa_min]

#     if gpa_max is not None:
#         result=[s for s in result if s ("gpa") <=gpa_max]

#     result result

# def sort_students(by="gpa", reverse=True):
    
#     เรียงลำดับนักศึกษา
#     by: "gpa"|"name"|"year"|"id"
#     reverse True = มาก->น้อย/ z->a (เหมาะกับgpa), False = น้อย->มาก/





    



    


