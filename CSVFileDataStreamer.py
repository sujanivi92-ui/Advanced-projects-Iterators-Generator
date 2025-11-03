import csv

def csv_reader(filename, min_salary):
    """Yield rows from CSV where Salary > min_salary"""
    with open(filename, newline='') as file:
        reader = csv.DictReader(file)
        for row in reader:
            if int(row["Salary"]) > min_salary:
                yield row


# Create sample CSV
with open("employees.csv", "w", newline='') as file:
    file.write("Name,Salary,Department\n")
    file.write("Alice,60000,IT\nBob,45000,HR\nCharlie,75000,Finance\nDavid,40000,Marketing\nEmma,90000,IT\n")

# Use generator
for record in csv_reader("employees.csv", 50000):
    print(record)
