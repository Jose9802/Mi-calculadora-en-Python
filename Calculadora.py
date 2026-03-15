git# Definimos funciones para que el código sea ordenado
def sumar(a, b): return a + b
def restar(a, b): return a - b
def multiplicar(a, b): return a * b
def dividir(a, b):
    if b == 0: return "Error: No se divide por cero"
    return a / b

# --- Inicio del programa ---
print("--- MI CALCULADORA PRO ---")
print("1. Sumar | 2. Restar | 3. Multiplicar | 4. Dividir")

opcion = input("Elige (1/2/3/4): ")
n1 = float(input("Primer número: "))
n2 = float(input("Segundo número: "))

if opcion == "1":
    print(f"Resultado: {sumar(n1, n2)}")
elif opcion == "2":
    print(f"Resultado: {restar(n1, n2)}")
elif opcion == "3":
    print(f"Resultado: {multiplicar(n1, n2)}")
elif opcion == "4":
    print(f"Resultado: {dividir(n1, n2)}")
else:
    print("Opción inválida")