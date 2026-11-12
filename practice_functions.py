def employee_details(name, city, age,salary):   
    '''Prints an employee's name, age, the city, and the salary.'''
    print( name + " is " + str(age) + " years old and is living in " + city + "." + " His salary is " + str(salary))

employee_details("Somtoo", "Norwich", 34 ,100000)

#Creating a function that reads a file and prints each line.
def read_file(filename):
    with open(filename, 'r') as f: #this code is a context manager that automatically closes the file after reading it.
        for line in f: #this loop iterates over each line in the file.
            print(line.strip()) #this removes any leading/trailing whitespace from the line.

read_file("people.csv")
