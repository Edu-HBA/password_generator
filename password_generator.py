import random

print("=== BIENVENIDO AL GENERADOR DE CONTRASEÑAS ===")

confirmed = False
characters = ""
password = ""

while confirmed == False:

    length = int(input("Ingrese la longitud de la contraseña (8-32): "))

    if length < 8 or length > 32:
        print("ERROR: La longitud debe estar entre 8 y 32.\n")
        continue

    mayus = input("¿Incluir mayúsculas? (s/n): ").lower()
    minus = input("¿Incluir minúsculas? (s/n): ").lower()
    nums  = input("¿Incluir números? (s/n): ").lower()

    if mayus != "s" and minus != "s" and nums != "s":
        print("ERROR: Debe seleccionar al menos un tipo de carácter.\n")
        continue

    print("\n--- RESUMEN DE PARÁMETROS ---")
    print("Longitud:", length)
    print("Mayúsculas:", mayus)
    print("Minúsculas:", minus)
    print("Números:", nums)
    print("-------------------------------")

    confirm = input("¿Los parámetros son correctos? (s/n): ").lower()

    if confirm == "s":
        confirmed = True
    else:
        print("\nVolviendo a solicitar parámetros...\n")
        
if mayus == "s":
    characters += "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
if minus == "s":
    characters += "abcdefghijklmnopqrstuvwxyz"
if nums == "s":
    characters += "0123456789"

for i in range(length):
    password += random.choice(characters)

print("\n=== CONTRASEÑA GENERADA ===")
print(password)
