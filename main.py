print("=== Welcome to PyDataProfiler ===")
print("\n") # auch print() 
employees=[
    {"id":1, "name":"Anna", "age":23, "salary":3200, "city":"Berlin"},
    {"id":2, "name":"Max", "age":31, "salary":4100, "city":"Stuttgart"},
    {"id":3, "name":"Lisa", "age":None, "salary":3500, "city":"Berlin"},
    {"id":4, "name":"Tom", "age":28, "salary":3900, "city":"Leipzig"},
    {"id":4, "name":"Tom", "age":28, "salary":3900, "city":"Leipzig"},
    {"id":5, "name":"Julia", "age":-5, "salary":4200, "city":"München"}
]

# MEETING, GREETING, DATA INFORMATION
username = str(input("What's your name?: ")) # auch ohne str am Anfang geht; str ist default Datentyp bei input
prog_name = "PyDataProfiler" # PEP 8 Style Guide für Python-Code; Dabei soll man schreiben: variable = variablenname, sondern nicht variable=variablenname
version = "0.1"
print("\n", "="*20, "\n")
print(f"\t{prog_name}", "\n")
print(f"\tVersion {version}")
print("\n", "="*20, "\n")
print(f"Welcome, {username}!",)
print()
print("=== DATA INFORMATION ===\n")
print(f"Number of rows: {len(employees)}")
print(f"Number of columns: {len(employees[0])}")
print(f"Columns: {", ".join(employees[0].keys())}\n")
print(f"Dataset type: {type(employees).__name__}")
print(f"Row type: {type(employees[0]).__name__}")

print()


# SALARY STATISTICS
salaries=[]
for sal in employees:
    salaries.append(sal.get("salary"))
# Alternative: List Comprehension: salaries = [sal.get("salary") for sal in employees]
#print(salaries) -> [3200, 4100, 3500, 3900, 3900, 4200]

total_salary = 0
quantity = 0
for sal in employees:
    total_salary += sal.get("salary")
    quantity += 1

print("=== SALARY STATISTICS ===\n")
print(f"Total salary: {total_salary:.2f}")
# Alternative: total_salary = sum(salaries)
avg_salary = total_salary/quantity
print(f"Mean salary: {avg_salary:.2f}")
print(f"Minimum salary: {min(salaries):.2f}")
print(f"Maximum salary: {max(salaries):.2f}")
print(f"Salary range: {(max(salaries)-min(salaries)):.2f}")

print()


# DATA QUALITY
missing_values = 0

for employee in employees:
    for value in employee.values():
        if value is None:
            missing_values += 1

total_cells = len(employees)*len(employees[0])
missing_percentage = (missing_values/total_cells)*100

print("=== DATA QUALITY ===\n")
print(f"Total cells: {total_cells}")
print(f"Missing values: {missing_values}")
print(f"Missing percentage: {missing_percentage:.2f}%")

print()


# INVALID RECORDS
invalid_records = []
valid_age_counter = 0
missing_age_counter = 0
invalid_age_counter = 0

for employee in employees:
    age = employee.get("age")
    if type(age) is int and 0 <= age <= 120:
        valid_age_counter += 1
    elif age is None:
        missing_age_counter += 1
    else:
        invalid_age_counter += 1
        invalid_records.append(employee)

print("=== INVALID RECORDS ===\n")
for record in invalid_records:
    print(f"ID: {record.get('id')} | Name: {record.get('name')} | Age: {record.get('age')}")

print()

# VALIDATION SUMMARY
print("=== VALIDATION SUMMARY ===\n")
print(f"Valid ages: {valid_age_counter}")
print(f"Missing ages: {missing_age_counter}")
print(f"Invalid ages: {invalid_age_counter}")
total = valid_age_counter + invalid_age_counter + missing_age_counter
if total == len(employees):
    print("Validation check: PASSED")
else:
    print("Validation check: FAILED!")

print()

# VALID AGE ANALYSIS
print("=== VALID AGE ANALYSIS ===\n")
valid_age = [employee.get("age") for employee in employees if type(employee.get("age")) is int and 0 <= employee.get("age") <= 120]
#print(valid_age) -> [23, 31, 28, 28]
mean_valid_age = sum(valid_age)/len(valid_age)
print(f"Mean valid age: {mean_valid_age:.2f}")

print()

# Record Signatures: Für jeden Mitarbeiter w. eine hashbare Repräsentation mithilfe eines Tupels erstellt
# for employee in employees:
#     print(tuple(employee.values()))

# Detect Duplicate Records, Analysis: Es geht um Exact Duplicates
print("=== DUPLICATES EXPLORING ===\n")
seen_records = set()
duplicate_records = []

for employee in employees:
    if not tuple(employee.items()) in seen_records:
        seen_records.add(tuple(employee.items()))
    else:
        duplicate_records.append(employee)

duplicate_count = len(employees)-len(seen_records)

print(f"Total records: {len(employees)}")
print(f"Unique records: {len(seen_records)}")
print(f"Duplicate records: {duplicate_count}")
print(f"Duplicate percentage: {(duplicate_count/len(employees)) * 100:.2f}%")

print()

print("=== DUPLICATE RECORDS ===\n")
for record in duplicate_records:
    print(f"ID: {record.get('id')} | Name: {record.get('name')} | Age: {record.get('age')} | Salary: {record.get('salary')} | City: {record.get('city')}")

print()

#