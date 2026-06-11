# Trial & erro practice too see where i need to improve on finctions

# EXERCISE 1: Declare a function _add_two_numbers_. It takes two parameters and it returns a sum.

def add_two_numbers(num1, num2):
    sum = num1 + num2
    return sum

#print(add_two_numbers(num1= 10, num2= 40))

#=====================================================================

# Exercise 2: Area of a circle is calculated as follows: area = π x r x r. 

# Write a function that calculates _area_of_circle.

def calculate_area_of_circle(r):
    pi = 3.14
    area = pi * r * r
    return area
    

#print(calculate_area_of_circle(10))

#=========================================================


# 3. Write a function called add_all_nums which takes arbitrary number of arguments and sums all the arguments. 
# Check if all the list items are number types. If not do give a reasonable feedback.
    
    
    
def add_all_nums(*nums):
    total = 0
    for num in nums:
        if type(num) == int or type(num) == float:
            total += num
        else:
            print("Warning type error")
    return total
    
    
#print(add_all_nums(2, 4, 6))   
        
 #===============================================================================       
 
 
#Temperature in °C can be converted to °F using this formula: °F = (°C x 9/5) + 32. 
# Write a function which converts °C to °F, _convert_celsius_to-fahrenheit_.


def _convert_celsius_to_fahrenheit(c):
    farenheit = (c * 9/5) + 32
    return farenheit
#print(_convert_celsius_to_fahrenheit(25))

#==================================================================================


# 5. Write a function called check-season, it takes a month parameter and 
# returns the season: Autumn, Winter, Spring or Summer.

def check_season():
    month = input("Enter a month to check the season you are on: ").lower()
    
    if month in ["december", "january", "february"]:
        return "Summer"
    elif month in ["march", "april", "may"]:
        return "Autumn"
    elif month in ["june","july","august"]:
        return "Winter"
    elif month in ["september","october","november"]:
        return "Spring"
    else:
        return "month non existent"
    

#print(check_season())  
 
#================================================================================ 


# 6. Write a function called calculate_slope which return the slope of a linear equation       

#slope = (y2 - y1) / (x2 - x1)

def calculate_slope(x1= 0, y1= 0, x2= 5, y2= 10):
    if x2 - x1 == 0:
        return "Slope undefined - vertical line"
    else:
        slope = (y2 - y1) / (x2 - x1)
    return slope


#print(calculate_slope())

#==================================================================

#7. Quadratic equation is calculated as follows: ax² + bx + c = 0. 
# Write a function which calculates solution set of a quadratic equation, _solve_quadratic_eqn_

def solve_quadratic_eqn(a, b, c):
    x = 10
    solution = (a * x)** 2 + (b * x) + c
    return solution 

#print(solve_quadratic_eqn(a= 2, b= 5, c= 4))

#==========================================================

# Functions with arbitrary number of arguments practice.

def list_my_goals(*goals):
    print("==CERTIFICATES==")
    for goal in goals:
        print (f"-{goal}")
        
#list_my_goals("Allison Software Testing Diploma", "WeThinkCode QA Certificate", "Automation QA Tester Certificate") 

def list_future_goals(*goals):
    for goal in goals:
        print(f"{goal}")
        
#list_future_goals("Allison DevOps Diploma", "ISTQB Agile Test Analyst")

def list_future_skills(*tools):
    print("\n==TOOLS==")
    for tool in tools:
        print(f"-{tool}")
        
#list_future_skills("Python", "Java", "Dotnet", "SQL", "Git","SwaggerUI", "Postman", "Sellenium")        
        
       
       
def print_details(**details): 
    print("\n==PERSONAL DETAILS==")       
    for key,value in details.items():
        print(f"{key}: {value}")
        
#print_details(firstname="Thapelo", lastname="Segwe", role= "Automation Tester", company="Deloitte", salary="35K")

#===================================================================


# 8. Declare a function named print_list. It takes a list as a parameter and 
# it prints out each element of the list.

def print_list(list):
    for x in list:
        print(x)
        
#print_list([2, 4, 6, 8, 10])

#======================================================================

#10. Declare a function named capitalize_list_items. 
# It takes a list as a parameter and it returns a capitalized list of items.

def capitalize_list_items(lst):
    result = []
    for item in lst:
        result.append(item.upper())
    return result

print(capitalize_list_items(["Python", "Java", "SQL"]))