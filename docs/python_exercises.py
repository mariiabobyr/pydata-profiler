employees=[
    {"id":1, "name":"Anna", "age":23, "salary":3200, "city":"Berlin"},
    {"id":2, "name":"Max", "age":31, "salary":4100, "city":"Stuttgart"},
    {"id":3, "name":"Lisa", "age":None, "salary":3500, "city":"Berlin"},
    {"id":4, "name":"Tom", "age":28, "salary":3900, "city":"Leipzig"},
    {"id":4, "name":"Tom", "age":28, "salary":3900, "city":"Leipzig"},
    {"id":5, "name":"Julia", "age":-5, "salary":4200, "city":"München"}
]
print(employees[0].get("name"))
print(employees[1].get("salary"))
print(employees[2].get("age"))
print(employees[-1].get("city"))
print(employees[3])
print(type(employees))
print(type(employees[0]))
print(type(employees[2].get("age")).__name__)
print("\n")

    # columns = []
    # for column_name in dataset[0].keys():
    #     columns.append(column_name)
    # # Alternative: columns = list(dataset[0].keys())

def salary_statistics(dataset):
    # SALARY STATISTICS
    salaries=[]
    for sal in dataset:
        salaries.append(sal.get("salary"))
    # Alternative: List Comprehension: salaries = [sal.get("salary") for sal in dataset]
    #print(salaries) -> [3200, 4100, 3500, 3900, 3900, 4200]
    min_salary = min(salaries)
    max_salary = max(salaries)

    total_salary = 0
    quantity = 0
    for employee in dataset:
        total_salary += employee.get("salary")
        quantity += 1

    dict_salary = {
        "count": quantity,
        "total": round(total_salary, 2),
        "mean": round(total_salary/quantity, 2),
        "minimum": min_salary,
        "maximum": max_salary,
        "range": max_salary - min_salary
    }

    return dict_salary