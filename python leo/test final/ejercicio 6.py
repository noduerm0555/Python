from unicodedata import numeric


num = int(input("Ingrese un numero entero positivo: "))

for i in range(1, 11):
    num = float(input(f"Ingrese el numero {i + 1}: "))
    numeric.append(num)
    
print("Lista de números:", numeric)
print("Suma de los numeros:", sum(numeric))