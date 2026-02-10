"""
if condition:   
statements

"""
num_1=float(input('enter your value or number 1='))
num_2=float(input('enter your value or number 2='))


choice=input('enter a choice +-*')

if choice=='+':
    print(f'addiction: {num_1 + num_2}') 
elif choice=='*':
    print(f'multiplication: {num_1 * num_2}') 
elif choice=='-':
    print(f'deduction: {num_1 - num_2}')


num_3=float(input('enter your number_3='))

choice=input('enter your choice *+-')
if choice=='+' and '+':
    print(f'add: {num_3 + num_2 + num_1}') 
elif choice=='-' and '-':
    print(f'minus:{num_3 - num_2 - num_1}') 
elif choice=='*' and '*':
    print(f'multiply:{num_3 * num_2 * num_1}')
    
    if choice=='+' and '*':
        print(f'add: {num_3 + num_2 * num_1}') 
elif choice=='-' and '+':
    print(f'minus:{num_3 - num_2 + num_1}') 
elif choice=='*' and '+':
    print(f'multiply:{num_3 * num_2 + num_1}')

    if choice=='+' and '-':
        print(f'add: {num_3 + num_2 - num_1}') 
elif choice=='-' and '*':
    print(f'minus:{num_3 - num_2 * num_1}') 
elif choice=='*' and '-':
    print(f'multiply:{num_3 * num_2 - num_1}')













