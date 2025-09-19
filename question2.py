
def add(a,b):
  result= a + b
  return result

def subtract (a, b):
  result= a - b
  return result

def multiply(a, b):
  result= a * b
  return result

def divide(a,b):
 if b == 0:
  print('cannot divide by 0')
    
 else:
   result= a/b
   return result
 
def main():
  try:
    number1= int(input("what is your first number:"))
    number2= int(input("what is your second number:"))
    print("""
         Choose operation: 
         1. Add 
         2. Subtract 
         3. Multiply 
         4. Divide

         """)
  
  
  
    operation= int(input('Enter choice 1-4: '))
  
  
    if operation == 1:
      result= add(number1, number2)
    elif operation ==2:
      result= subtract(number1, number2)
    elif operation == 3:
      result= multiply(number1, number2)
    elif operation == 4:
      result= divide(number1, number2)
    else:
      print('enter a valid operation')
    print(result)
  except ValueError:
    print('enter a number')
main()