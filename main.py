employees=[
    {"id":1, "name":"Anna", "age":23, "salary":3200, "city":"Berlin"},
    {"id":2, "name":"Max", "age":31, "salary":4100, "city":"Stuttgart"},
    {"id":3, "name":"Lisa", "age":None, "salary":3500, "city":"Berlin"},
    {"id":4, "name":"Tom", "age":28, "salary":3900, "city":"Leipzig"},
    {"id":4, "name":"Tom", "age":28, "salary":3900, "city":"Leipzig"},
    {"id":5, "name":"Julia", "age":-5, "salary":4200, "city":"München"}
]

print("=== Welcome to PyDataProfiler ===")
# MEETING, GREETING, DATA INFORMATION
username = str(input("What's your name?: ")) # auch ohne str am Anfang geht; str ist default Datentyp bei input
prog_name = "PyDataProfiler" # PEP 8 Style Guide für Python-Code; Dabei soll man schreiben: variable = variablenname, sondern nicht variable=variablenname
version = "0.1"
print("\n", "="*20, "\n")
print(f"\t{prog_name}", "\n")
print(f"\tVersion {version}")
print("\n", "="*20, "\n")
print(f"Welcome, {username}!")

print() # auch print("\n")

def dataset_info():
    # DATA INFORMATION
    print("=== DATA INFORMATION ===\n")
    print(f"Number of rows: {len(employees)}")
    print(f"Number of columns: {len(employees[0])}")
    print(f"Columns: {", ".join(employees[0].keys())}\n")
    print(f"Dataset type: {type(employees).__name__}")
    print(f"Row type: {type(employees[0]).__name__}")

print()

def salary_statistics():
    # SALARY STATISTICS
    salaries=[]
    for sal in employees:
        salaries.append(sal.get("salary"))
    # Alternative: List Comprehension: salaries = [sal.get("salary") for sal in employees]
    #print(salaries) -> [3200, 4100, 3500, 3900, 3900, 4200]

    total_salary = 0
    quantity = 0
    for employee in employees:
        total_salary += employee.get("salary")
        quantity += 1

    print("=== SALARY STATISTICS ===\n")
    print(f"Total salary: {total_salary:.2f}")
    # Alternative: total_salary = sum(salaries)
    avg_salary = total_salary/quantity
    min_salary = min(salaries)
    max_salary = max(salaries)
    print(f"Mean salary: {avg_salary:.2f}")
    print(f"Minimum salary: {min_salary:.2f}")
    print(f"Maximum salary: {max_salary:.2f}")
    print(f"Salary range: {max_salary - min_salary:.2f}")

    print()

def data_quality():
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

def age_validation():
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

def duplicate_analysis():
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

def city_freq_analysis():
    # Frequency Analysis
    print("=== CITY FREQUENCY ANALYSIS ===\n")

    cities = []

    for employee in employees:
        if not employee.get("city") in cities:
            cities.append(employee.get("city"))
        else:
            pass

    city_frequencies = {city: 0 for city in cities}

    for employee in employees:
        if employee.get("city") == "Berlin":
            city_frequencies["Berlin"] += 1
        elif employee.get("city") == "Stuttgart":
            city_frequencies["Stuttgart"] += 1
        elif employee.get("city") == "Leipzig":
            city_frequencies["Leipzig"] += 1
        elif employee.get("city") == "München":
            city_frequencies["München"] += 1

    unique_cities = set()

    for employee in employees:
        if not employee.get("city") in unique_cities:
            unique_cities.add(employee.get("city"))
        else:
            pass


    print(f"""Berlin: {city_frequencies.get("Berlin")} ({(city_frequencies.get("Berlin")/len(employees)) * 100:.2f}%)
    Stuttgart: {city_frequencies.get("Stuttgart")} ({(city_frequencies.get("Stuttgart")/len(employees)) * 100:.2f}%)
    Leipzig: {city_frequencies.get("Leipzig")} ({(city_frequencies.get("Leipzig")/len(employees)) * 100:.2f}%)
    München: {city_frequencies.get("München")} ({(city_frequencies.get("München")/len(employees)) * 100:.2f}%)""")
    print(f"Unique cities: {len(unique_cities)}\n") # theoretisch kann man einfach len(city_frequencies) eingeben und kein extra set erstellen

    for city, anzahl in city_frequencies.items():
        balken = "█" * anzahl
        print(f"{city:<10} | {balken} ({anzahl})") # city:<10 bedeutet, dass der gesamte Block der Länge 10 ist "Berlin    " ... Name der Stadt(6 Buchstaben) und 4 Leerzeichen; Die Länge des Blöcks beträgt maximal 10

    print()

def missing_values():
    # Missing Values per Column
    print("=== MISSING VALUES PER COLUMN ===\n")

    for employee in employees:
        missing_values = {key: 0 for key in employee.keys()}


    for employee in employees:
        for key in employee.keys():
            if employee.get(key) is None:
                missing_values[key] += 1
            else:
                pass

    column_quality_summary = {key: {} for key in employees[0].keys()}

    for key in column_quality_summary.keys():
        column_quality_summary[key].update({"present": 0, "missing": 0, "missing percentage (in %)": 0.00})

    for employee in employees:
        for key in employee.keys():
            if employee[key] is None:
                column_quality_summary[key]["missing"] += 1
            else:
                column_quality_summary[key]["present"] += 1

    for key in column_quality_summary.keys():
        if column_quality_summary[key]["missing"] >= 1:
            column_quality_summary[key]["missing percentage (in %)"] = column_quality_summary[key]["missing"]/len(employees) * 100

    print(f"""id: {missing_values.get("id")} ({(missing_values.get("id")/len(employees)) * 100:.2f}%)
    name: {missing_values.get("name")} ({(missing_values.get("name")/len(employees)) * 100:.2f}%)
    age: {missing_values.get("age")} ({(missing_values.get("age")/len(employees)) * 100:.2f}%)
    salary: {missing_values.get("salary")} ({(missing_values.get("salary")/len(employees)) * 100:.2f}%)
    city: {missing_values.get("city")} ({(missing_values.get("city")/len(employees)) * 100:.2f}%)""")

    print()

def sort():
    # Sort
    # sorted_salaries = sorted(salaries)
    # print(f"Sorted salaries: {sorted_salaries}")
    # ursprüngliche Liste salaries ist nicht geändert

    print("=== CITY RANKING ===\n")
    sorted_cities = sorted(city_frequencies)

    for city in sorted_cities:
        print(f"{city}: {city_frequencies[city]}\n")

    print("=== MISSING VALUE RANKING ===\n")
    sorted_missing_values = sorted(missing_values)

    for missing_value in sorted_missing_values:
        print(f"{missing_value}: {missing_values[missing_value]}")

    print()

def menu():
    print("""Select an anylysis:
    1. Dataset information
    2. Salary statistics
    3. Data quality analysis
    4. Age validation
    5. Duplicate analysis
    6. City frequency analysis
    7. Missing values per column
    8. Full analysis
    0. Exit""")
    choice = int(input("Enter your choice: "))
    while choice < 0 or choice > 8:
        print("Invalid choice! Please try again!")
        choice = int(input("Enter your choice: "))

    if choice == 1:
        print("\nDataset information is selected\n")
        dataset_info()
        print()
        menu()
    elif choice == 2:
        print("\nSalary statistics is selected\n")
        salary_statistics()
        print()
        menu()
    elif choice == 3:
        print("\nData quality analysis is selected\n")
        data_quality()
        print()
        menu()
    elif choice == 4:
        print("\nAge validation is selected\n")
        age_validation()
        print()
        menu()
    elif choice == 5:
        print("\nDuplicate analysis is selected\n")
        duplicate_analysis()
        print()
        menu()
    elif choice == 6:
        print("\nCity frequency analysis is selected\n")
        city_freq_analysis()
        print()
        menu()
    elif choice == 7:
        print("\nMissing values per column is selected\n")
        missing_values()
        print()
        menu()
    elif choice == 8:
        print("\nFull analysis is selected\n")
        dataset_info()
        salary_statistics()
        data_quality
        age_validation()
        duplicate_analysis()
        city_freq_analysis()
        missing_values()
        print()
        menu()
    elif choice == 0:
        print("Exit is selected\n")
        continuation = input("Would you like to continue? (y/n): ")
        while continuation != "y" and continuation != "n":
            print("Invalid choice! Please try again!")
            continuation = input("Would you like to continue? (y/n): ")
        if continuation == "y":
            menu()
        elif continuation == "n":
            print("Thank you! Bye!")

menu()