def prime_checker(number):
    q_divisibles = 0
    for i in range(1, number + 1):
        if number % i == 0:
            q_divisibles += 1
    # q_divisibles sobre dos no es primo ya que el dos va por la division por 1 y por el numero en si mismo
    # por lo que sobre dos ya serian mas divisiones limpias
    if q_divisibles == 2:
        print("It's a prime number.")
    elif q_divisibles > 2:
        print("It's not a prime number.")


n = int(input("Check this number: "))
prime_checker(number=n)
