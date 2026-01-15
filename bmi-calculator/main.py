height = float(input("enter your height in m: "))
weight = float(input("enter your weight in kg: "))

bmi_data = weight / height ** 2
bmi_round_up = round(bmi_data)
print(bmi_data)
print(bmi_round_up)

if bmi_round_up >= 35:
    print(f'Your BMI is {bmi_round_up}, you are clinically obese.')
elif bmi_round_up >= 30:
    print(f'Your BMI is {bmi_round_up}, you are obese.')
elif bmi_round_up >= 25:
    print(f'Your BMI is {bmi_round_up}, you are slightly overweight.')
elif bmi_round_up >= 18.5:
    print(f'Your BMI is {bmi_round_up}, you have a normal weight.')
else:
    print(f'Your BMI is {bmi_round_up}, you are underweight.')
