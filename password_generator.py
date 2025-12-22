from password_utils import (
    LENGTH_LIMITS,
    validate_length,
    validate_preferences,
    build_char_list,
    generate_password
)

def request_length():
    valid_length = False
    
    while valid_length == False:
        length = int(input(f"Ingrese la longitud de la contraseña ({LENGTH_LIMITS[0]}-{LENGTH_LIMITS[1]}): "))
        
        if validate_length(length):
            valid_length = True
        else:
            print(f"ERROR: La longitud debe estar entre {LENGTH_LIMITS[0]} y {LENGTH_LIMITS[1]}.\n")
    
    return length


def request_preferences():

    preferences = {
        "mayusculas": False,
        "minusculas": False,
        "numeros": False,
        "especiales": False
    }
    
    response = input("¿Incluir mayúsculas? (s/n): ").lower()
    preferences["mayusculas"] = response == "s"
    
    response = input("¿Incluir minúsculas? (s/n): ").lower()
    preferences["minusculas"] = response == "s"
    
    response = input("¿Incluir números? (s/n): ").lower()
    preferences["numeros"] = response == "s"
    
    response = input("¿Incluir caracteres especiales? (s/n): ").lower()
    preferences["especiales"] = response == "s"
    
    return preferences


def show_summary(length, preferences):

    print("\n--- RESUMEN DE PARÁMETROS ---")
    print(f"Longitud: {length}")
    print("Tipos de caracteres:")
    
    descriptions = {
        "mayusculas": "Mayúsculas",
        "minusculas": "Minúsculas",
        "numeros": "Números",
        "especiales": "Caracteres especiales"
    }
    
    for key, value in preferences.items():
        if value == True:
            status = "Sí"
        else:
            status = "No"
        print(f"  - {descriptions[key]}: {status}")
    
    print("-------------------------------")


# FUNCIÓN PRINCIPAL

def main():
    print("--- BIENVENIDO AL GENERADOR DE CONTRASEÑAS ---")
    
    confirmed = False
    
    while not confirmed:
        
        length = request_length()
        preferences = request_preferences()
        
        if not validate_preferences(preferences):
            print("ERROR: Debe seleccionar al menos un tipo de carácter.\n")
            continue
        
        show_summary(length, preferences)
        
        confirm = input("¿Los parámetros son correctos? (s/n): ").lower()
        if confirm == "s":
            confirmed = True
        else:
            print("\nVolviendo a solicitar parámetros...\n")
    
    char_list = build_char_list(preferences)
    
    password = generate_password(length, char_list)
    
    print("\n=== CONTRASEÑA GENERADA ===")
    print(password)

main()
