import math as m  #importing a math module

G0 = 9.80665       # Gravitational acceleration [m/s^2]
R_AIR = 287.058    # Gas constant of air [J/(kg*K)]
GAMMA = 1.4       # Ratio of specific heats
MU_AIR = 0.00001789     #Air viscosity [Pa*s]



def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y != 0:
        return x / y
    else:
        return "Error: Cannot divide by zero."

def power(x, y):
    return x ** y

def logari_zm(x,y):
    return m.log(x,y)

def speed_of_sound(T):
    return m.sqrt(GAMMA * R_AIR * T)    #T= Temprature in Kelvin

def dynamic_pressure(rho, V):
    return 0.5 * rho * V**2     #rho= air density #V= air speed

def lift_force(rho, V, Cl, S):   #Cl= Lift Coefficient #S= Wing Reference Area #rho= air density #V= air speed
    return 0.5 * rho * V**2 * S * Cl

def drag_force(rho, V, Cd, S):   #Cd= Drag Coefficient #S= Wing Reference Area #rho= air density #V= air speed
    return 0.5 * rho * V**2 * S * Cd

def stall_speed(W, rho, Clmax, S):   #Clmax= Lift Coefficient maximum #S= Wing Reference Area #rho= air density #W= Aircraft weight
    return m.sqrt(2 * W / (rho * S * Clmax))

def reynolds_number(rho, L, V):     #rho= air density #V= Flow velocity #L= characteristic length 
    return rho * V * L / MU_AIR

def induced_drag_coefficient(Cl, e, AR):     #Cl= Lift Cofficient #AR= wing aspect ratio #e= oswald efficiency factor
    return Cl ** 2 / (m.pi * e * AR)

def breguet_range(V, TSFC, LD, W0, W1):
    if V <= 0 or TSFC <= 0 or LD <= 0 or W1 <= 0 or W1 >= W0:
        raise ValueError("Invalid Breguet range inputs.")

    return (V * 3600 / TSFC) * LD * m.log(W0 / W1)

def turn_performance(V, bank):
    phi = m.radians(bank)
    n = 1 / m.cos(phi)
    radius = V**2 / (G0 * m.tan(phi))
    rate = m.degrees(G0 * m.tan(phi) / V)
    return n, radius, rate  #bank= bank angle #V= airspeed #N= load factor

while True:
    print("\nMath Calculator Menu:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exponentiation")
    print("6. Logarithm")
    print("7. Speed of sound")
    print("8. Dynamic pressure")
    print("9. Lift force")
    print("10. Drag force")
    print("11. Stall Speed")
    print("12. Reynolds number")
    print("13. Induced Drag Coefficient")
    print("14. Breguet Range")
    print("15. Level Turn")
    print("16. Exit")


    choice = input("Enter your choice [1-16]:")


    if choice == '16':
        print("Exiting the calculator. Goodbye!")
        break

    if choice in ('1', '2', '3', '4', '5','6'):
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input. Please enter numeric values.")
            continue

        if choice == '1':
            result = add(num1, num2)
            print(f"Result: {num1} + {num2} = {result}")

        elif choice == '2':
            result = subtract(num1, num2)
            print(f"Result: {num1} - {num2} = {result}")

        elif choice == '3':
            result = multiply(num1, num2)
            print(f"Result: {num1} * {num2} = {result}")

        elif choice == '4':
            result = divide(num1, num2)
            print(f"Result: {num1} / {num2} = {result}")

        elif choice == '5':
            result = power(num1, num2)
            print(f"Result: {num1} ^ {num2} = {result}")

        elif choice == '6':
            result = logari_zm(num1,num2)
            print(f"Result: {m.log(num1,num2)} = {result}")

    if choice == '7':
        try:
            T = float(input("Enter temperature T [K]: "))
            result = speed_of_sound(T)
            print(f"Speed of sound = {result:.3f} m/s")
        except ValueError:
            print("Invalid temperature.")
        continue

    if choice == '8':
            try:
                rho = float(input("Enter air density [kg/m^3]: "))
                V = float(input("Enter airspeed [m/s]: "))
                result = dynamic_pressure(rho, V)
                print(f"Dynamic pressure = {result:.3f} Pa")
            except ValueError:
                print("Invalid inputs.")
            continue

    if choice == '9':
            try:
                rho = float(input("Enter air density [kg/m^3]: "))
                V = float(input("Enter airspeed [m/s]: "))
                Cl = float(input("Enter lift coefficient: "))
                S = float(input("Enter wing reference area [m^2]: "))
                result = lift_force(rho, V, Cl, S)
                print(f"Lift force = {result:.3f} N")
            except ValueError:
                print("Invalid inputs.")
            continue

    if choice == '10':
            try:
                rho = float(input("Enter air density [kg/m^3]: "))
                V = float(input("Enter airspeed [m/s]: "))
                Cd = float(input("Enter drag coefficient: "))
                S = float(input("Enter wing reference area [m^2]: "))
                result = drag_force(rho, V, Cd, S)
                print(f"Drag force = {result:.3f} N")
            except ValueError:
                print("Invalid inputs.")
            continue

    if choice == '11':
                try:
                    rho = float(input("Enter air density [kg/m^3]: "))
                    W = float(input("Enter aircraft weight [N]: "))
                    Clmax = float(input("Enter lift coefficient max: "))
                    S = float(input("Enter wing reference area [m^2]: "))
                    result = stall_speed(W, rho, Clmax, S)
                    print(f"Stall speed = {result:.3f} m/s")
                except ValueError:
                    print("Invalid inputs.")
                continue
    if choice == '12':
                try:
                    rho = float(input("Enter air density [kg/m^3]: "))
                    V = float(input("Enter flow velocity [m/s]: "))
                    L = float(input("Enter characteristic length [m]: "))
                    result = reynolds_number(rho, L, V)
                    print(f"Reynolds number = {result:.3f} ")
                except ValueError:
                    print("Invalid inputs.")
                continue
    
    if choice == '13':
            try:
                Cl = float(input("Enter lift cofficient: "))
                e = float(input("Enter oswald efficiency factor: "))
                AR = float(input("Enter wing aspect ratio: "))
                result = induced_drag_coefficient(Cl, e, AR)
                print(f"Induced Drag Coefficient = {result:.3f} ")
            except ValueError:
                print("Invalid inputs.")
            continue

    if choice == '14':
            try:
                W0 = float(input("Enter starting weight [N]: "))
                W1 = float(input("Enter ending weight [N]: "))
                V = float(input("Enter Speed: [m/s] "))
                LD = float(input("Enter Lift to Drag ratio: "))
                TSFC = float(input("Enter consumption rate [1/hour]:"))
                result = breguet_range(V, TSFC, LD, W0, W1)
                print(f"Breguet Range = {result:.3f} m")
            except ValueError:
                print("Invalid inputs.")
            continue
    
    if choice == '15':
        try:
            V = float(input("Enter airspeed [m/s]: "))
            bank = float(input("Enter bank angle [degrees]: "))

            if V <= 0 or not 0 < bank < 90:
                raise ValueError

            n, radius, rate = turn_performance(V, bank)

            print(f"Load factor = {n:.2f}")
            print(f"Turn radius = {radius:.2f} m")
            print(f"Turn rate = {rate:.2f} degrees/s")

        except ValueError:
            print("Enter positive speed and a bank angle between 0 and 90 degrees.")
        continue

    if choice not in ('1', '2', '3', '4', '5', '6',
                      '7', '8', '9', '10', '11', '12', '13', '14', '15', '16'):
        print("Invalid choice.")