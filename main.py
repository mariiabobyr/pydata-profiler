print("Welcome to PyDataProfiler")
print("\n")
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

username=str(input("What's your name?: "))
prog_name="PyDataProfiler"
version="0.1"
print("\n","="*20, "\n")
print(f"\t{prog_name}", "\n")
print(f"\tVersion {version}")
print("\n","="*20, "\n")
print(f"Welcome, {username}!",)
print("\n")

print("===DATA INFORMATION===")
print(f"Number of rows: {len(employees)}")
print(f"Number of columns: {len(employees[0])}")
print(f"Columns:{", ".join(employees[0].keys())}\n")
print(f"Dataset type: {type(employees).__name__}")
print(f"Row type: {type(employees[0]).__name__}")