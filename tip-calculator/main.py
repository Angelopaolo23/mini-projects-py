# DIA 02
print('Welcome to the tip calculator.')
bill = float(input('What was the total bill: '))
people = int(input('How many people to split the bill? '))
tip_percentage = int(input('What percentage tip would you like to give? 10, 12, or 15? '))
monto_individual1 = (bill /people) * ((tip_percentage + 100)/100)
print(f'Each person should pay: {monto_individual1}')

#monto_individual2 = (bill * (tip_percentage / 100)) / people
#print(monto_individual2)
