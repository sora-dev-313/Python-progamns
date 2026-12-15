print('Welcome to My House My Life, except from Wish')
house_price = float(input('Tell me the price of the house: '))
monthly_salary = float(input('Tell me your monthly salary: '))
years = int(input('Tell me in how many years you plan to pay for the house: '))

installment = house_price / (years * 12)
limit = monthly_salary * 0.30

if installment <= limit:
    print('Loan approved!')
else:
    print('Loan denied!')
