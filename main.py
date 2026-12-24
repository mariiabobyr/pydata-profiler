employees=[
    {"id":1, "name":"Anna", "age":23, "salary":3200, "city":"Berlin"},
    {"id":2, "name":"Max", "age":31, "salary":4100, "city":"Stuttgart"},
    {"id":3, "name":"Lisa", "age":None, "salary":3500, "city":"Berlin"},
    {"id":4, "name":"Tom", "age":28, "salary":3900, "city":"Leipzig"},
    {"id":4, "name":"Tom", "age":28, "salary":3900, "city":"Leipzig"},
    {"id":5, "name":"Julia", "age":-5, "salary":4200, "city":"München"}
]

sample_data = [
    {"id": 1, "name": "Alex", "age": 20,
     "salary": 1000, "city": "Hamburg"},
    {"id": 2, "name": "Emma", "age": 25,
     "salary": 2000, "city": "Hamburg"}
]

list1 = []

list2 = [
    {"th": 1, "ld": "Alex", "dr": 20,
    "salary": 1000},
    {"id": 2, "name": "Emma", "age": 25,
    "salary": 2000, "city": "Hamburg"}
]

def welcome():
    print("=== Welcome to PyDataProfiler ===")
    # MEETING, GREETING, DATA INFORMATION
    username = input("What's your name?: ") # auch ohne str am Anfang geht; str ist default Datentyp bei input
    PROGRAM_NAME = "PyDataProfiler" # PEP 8 Style Guide für Python-Code; Dabei soll man schreiben: variable = variablenname, sondern nicht variable=variablenname
    VERSION = "0.1"
    print("\n", "="*20, "\n")
    print(f"\t{PROGRAM_NAME}", "\n")
    print(f"\tVersion {VERSION}")
    print("\n", "="*20, "\n")
    print(f"Welcome, {username}!")
    print() # auch print("\n")

def get_columns(dataset):
    columns = []

    for record in dataset:
        for key in record.keys():
            column = key

            if column not in columns:
                columns.append(column)

    return columns

def dataset_info(dataset):

    row_type = type(dataset[0]).__name__
    if len(dataset) == 0:
        row_type = None

    dict_info = {
        "row_count": len(dataset),
        "column_count": len(get_columns(dataset)),
        "columns": get_columns(dataset),
        "dataset_type": type(dataset).__name__,
        "row_type": row_type
    }

    return dict_info

def print_dataset_info(info):
    print("=== DATA INFORMATION ===\n")
    print(f"Number of rows: {info.get("row_count")}")
    print(f"Number of columns: {info.get("column_count")}")
    print(f"Columns: {", ".join(info.get("columns"))}")
    print(f"Dataset type: {info.get("dataset_type").__name__}")
    print(f"Row type: {info.get("row_type").__name__}")
    print()

def numerical_statistics(dataset, column):
    # NUMERICAL STATISTICS
    num_values = []
    for data in dataset:
        if type(data.get(column)) in (int, float):
            num_values.append(data.get(column))
    # Alternative: List Comprehension: num_values = [data.get(column) for data in dataset]
    #print(num_values) -> [3200, 4100, 3500, 3900, 3900, 4200]
    total = sum(num_values)
    count = len(num_values)
    minimum = min(num_values) 
    maximum = max(num_values) 

    dict_num = {
        "count": count,
        "total": round(total, 2),
        "mean": round(total/count, 2),
        "minimum": minimum,
        "maximum": maximum,
        "range": maximum - minimum
    }

    return dict_num

def print_numerical_statistics(numerical_stat):
    print("=== NUMERICAL STATISTICS ===\n")
    if type(numerical_stat.get("total")) in (int, float):
        print(f"Total: {numerical_stat.get("total"):.2f}")
    elif type(numerical_stat.get("mean")) in (int, float):
        print(f"Mean: {numerical_stat.get("mean"):.2f}")
    elif type(numerical_stat.get("minimum")) in (int, float):
        print(f"Minimum: {numerical_stat.get("minimum"):.2f}")
    elif type(numerical_stat.get("maximum")) in (int, float):
        print(f"Maximum: {numerical_stat.get("maximum"):.2f}")
    elif type(numerical_stat.get("range")) in (int, float):
        print(f"Range: {numerical_stat.get("range"):.2f}")
    else:
        print("N/A")
    print()

def data_quality(dataset):
    # DATA QUALITY
    missing_values = 0

    for employee in dataset:
        for value in employee.values():
            if value is None:
                missing_values += 1

    total_cells = len(dataset)*len(get_columns(dataset))
    if total_cells != 0:
        missing_percentage = (missing_values/total_cells)*100
    else:
        missing_percentage = 0.00

    dict_quality ={
        "total_cells": total_cells,
        "missing_count": missing_values,
        "missing_percentage": missing_percentage
    }

    return dict_quality

def print_data_quality(quality_info):
    print("=== DATA QUALITY ===\n")
    print(f"Total cells: {quality_info.get("total_cells")}")
    print(f"Missing values: {quality_info.get("missing_count")}")
    print(f"Missing percentage: {quality_info.get("missing_percentage"):.2f}%")
    print()

def numerical_validation(dataset, column, min_value, max_value, integer_only=False):
    # INVALID RECORDS
    invalid_records = []
    valid_values = []
    valid_values_counter = 0
    missing_values_counter = 0
    invalid_values_counter = 0
    consistency_check = ""

    for data in dataset:
        age = data.get(column)
        if type(age) is int and min_value <= age <= max_value:
            valid_values_counter += 1
            valid_values.append(age)
        elif age is None:
            missing_values_counter += 1
        else:
            invalid_values_counter += 1
            invalid_records.append(data)

    if len(valid_values) != 0:
        mean_valid_values = sum(valid_values)/len(valid_values)

    total = valid_values_counter + invalid_values_counter + missing_values_counter
    if total == len(dataset):
        consistency_check = "PASSED"
    else:
        consistency_check = "FAILED"

    dict_age_validation = {
        "valid_count": valid_values_counter,
        "missing_count": missing_values_counter,
        "invalid_count": invalid_values_counter,
        "mean_valid_value": mean_valid_values,
        "invalid_records": invalid_records,
        "consistency_check": consistency_check
    }

    return dict_age_validation

def print_numerical_validation(age_info):
    print("=== AGE ANALYSIS ===\n")
    print(f"Valid ages: {age_info.get('valid_count')}")
    print(f"Missing ages: {age_info.get('missing_count')}")
    print(f"Invalid ages: {age_info.get('invalid_count')}")
    print()
    print("=== INVALID RECORDS ===\n")
    for employee in age_info.get('invalid_records'):
        print(f"ID: {employee.get('id')} | Name: {employee.get('name')} | Age: {employee.get('age')}")
    print()
    print(f"Mean valid age: {age_info.get('mean_valid_value'):.2f}")
    print(f"Validation check: {age_info.get('consistency_check')}")
    print()

def duplicate_analysis(dataset):
    # Detect Duplicate Records, Analysis: Es geht um Exact Duplicates
    seen_records = set()
    duplicate_records = []

    for employee in dataset:
        if tuple(employee.items()) not in seen_records:
            seen_records.add(tuple(employee.items()))
        else:
            duplicate_records.append(employee)

    duplicate_count = len(dataset)-len(seen_records)

    duplicate_percentage = float(duplicate_count/len(dataset) * 100)

    dict_duplicates  = {
        'total_count': len(dataset),
        'unique_count': len(seen_records),
        'duplicate_count': duplicate_count,
        'duplicate_percentage': duplicate_percentage,
        'duplicate_records': duplicate_records
        }

    return dict_duplicates

def print_duplicates_analysis(duplicates_info):
    print("=== DUPLICATES EXPLORING ===\n")
    print(f"Total records: {duplicates_info.get('total_count')}")
    print(f"Unique records: {duplicates_info.get('unique_count')}")
    print(f"Duplicate records: {duplicates_info.get('duplicate_count')}")
    print(f"Duplicate percentage: {duplicates_info.get('duplicate_percentage'):.2f}%")
    print()
    print("=== DUPLICATE RECORDS ===\n")
    for record in duplicates_info.get('duplicate_records'):
        print(f"ID: {record.get('id')} | Name: {record.get('name')} | Age: {record.get('age')} | Salary: {record.get('salary')} | City: {record.get('city')}")
    print()

def city_freq_analysis(dataset):
    cities = []

    for employee in dataset:
        cities.append(employee.get('city'))

    city_frequencies = {city: 0 for city in cities}

    for city in cities:
        city_frequencies[city] += 1
    # Alternative:
    # for city in cities:
    #   city_frequencies[city] = city_frequencies.get(city, 0) + 1    

    relative_frequencies = {city: 0 for city in cities}

    for city in cities:
        relative_frequencies[city] = (city_frequencies.get(city) / len(dataset)) * 100

    dict_city_freq = {
        'total_count': len(cities),
        'unique_count': len(set(cities)),
        'frequencies': city_frequencies,
        'relative_frequencies': relative_frequencies
    }

    return dict_city_freq

def print_city_freq(city_freq_info):
    print("=== CITY FREQUENCY ANALYSIS ===\n")
    print(f"Total: {city_freq_info.get('total_count')}")
    print(f"Unique cities: {city_freq_info.get('unique_count')}")
    for city, anzahl in city_freq_info.get('frequencies').items():
        print(f"\t{city}: {anzahl} ({city_freq_info.get('relative_frequencies').get(city):.2f}%)")
    print()

def missing_values(dataset):
    column_quality_summary = {key: {} for key in dataset[0].keys()}

    for key in column_quality_summary.keys():
        column_quality_summary[key].update({"present": 0, "missing": 0, "missing_percentage": 0.00})

    for employee in dataset:
        for key in employee.keys():
            if employee[key] is None:
                column_quality_summary[key]["missing"] += 1
            else:
                column_quality_summary[key]["present"] += 1

    for key in column_quality_summary.keys():
        if column_quality_summary[key]["missing"] >= 1:
            column_quality_summary[key]["missing_percentage"] = column_quality_summary[key]["missing"]/len(dataset) * 100

    dict_missing_values = {
        'id': column_quality_summary.get('id'),
        'name': column_quality_summary.get('name'),
        'age': column_quality_summary.get('age'),
        'salary': column_quality_summary.get('salary'),
        'city': column_quality_summary.get('city')
    }

    return dict_missing_values

def print_missing_values(missing_values_info):
    print("=== MISSING VALUES PER COLUMN ===\n")
    for key in missing_values_info.keys():
        print(f"{key}: {missing_values_info[key]["missing"]} ({(missing_values_info[key]["missing_percentage"]):.2f}%)")
    print()

def full_analysis(dataset):
    print_dataset_info(dataset_info(dataset))
    print_numerical_statistics(numerical_statistics(dataset, "salary"))
    print_data_quality(data_quality(dataset))
    print_numerical_validation(numerical_validation(dataset, "age", 0, 120, True))
    print_duplicates_analysis(duplicate_analysis(dataset))
    print_city_freq(city_freq_analysis(dataset))
    print_missing_values(missing_values(dataset))
    print()

def menu(dataset):
    while True:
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
        choice = input("Enter your choice: ")
        while choice not in {"0", "1", "2", "3", "4", "5", "6", "7", "8"}:
            print("Invalid choice! Please try again!")
            choice = input("Enter your choice: ")

        if choice == "1":
            print("\nDataset information is selected\n")
            print_dataset_info(dataset_info(dataset))
            print()
        elif choice == "2":
            print("\nSalary statistics is selected\n")
            print_numerical_statistics(numerical_statistics(dataset, "salary"))
            print()
        elif choice == "3":
            print("\nData quality analysis is selected\n")
            print_data_quality(data_quality(dataset))
            print()
        elif choice == "4":
            print("\nAge validation is selected\n")
            print_numerical_validation(numerical_validation(dataset, "age", 0, 120, True))
            print()
        elif choice == "5":
            print("\nDuplicate analysis is selected\n")
            print_duplicates_analysis(duplicate_analysis(dataset))
            print()
        elif choice == "6":
            print("\nCity frequency analysis is selected\n")
            print_city_freq(city_freq_analysis(dataset))
            print()
        elif choice == "7":
            print("\nMissing values per column is selected\n")
            print_missing_values(missing_values(dataset))
            print()
        elif choice == "8":
            print("\nFull analysis is selected\n")
            full_analysis(dataset)
        elif choice == "0":
            print("Exit is selected\n")
            continuation = input("Would you like to continue? (y/n): ")
            while continuation != "y" and continuation != "n":
                print("Invalid choice! Please try again!")
                continuation = input("Would you like to continue? (y/n): ")
            if continuation == "n":
                print("Thank you! Bye!")
                break
            else:
                pass

def main(dataset):
    welcome()
    menu(dataset)

main(employees)
main(sample_data)