def calculate_average(backend, frontend, design):
    return (backend + frontend + design) / 3

def get_grade(average):
    if average >= 80: return "A"
    if average >= 70: return "B"
    if average >= 60: return "C"
    if average >= 50: return "D"
    return "E"

def create_student_report(name, backend, frontend, design):
    avg = calculate_average(backend, frontend, design)
    if avg.is_integer(): avg = int(avg)
    
    return {
        'name': name,
        'Backend': backend,
        'Frontend': frontend,
        'Design': design,
        'average': avg,
        'grade': get_grade(avg)
    }

def main():
    name = input("Enter student name: ")
    backend = int(input("Enter Backend marks: "))
    frontend = int(input("Enter Frontend marks: "))
    design = int(input("Enter Design marks: "))
    
    report = create_student_report(name, backend, frontend, design)
    print("\nOutput:")
    print(report)

main()
