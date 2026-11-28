
# Muestra el menú y devuelve la opción elegida.
def mostrar_menu():
    print("\n--- MENU DEL BLOG ---")
    print("1. Ver todos los posts")
    print("2. Buscar por titulo")
    print("3. Filtrar por tag")
    print("4. Validar posts")
    print("5. Salir")

    try:
        return int(input("Elige una opción: "))
    except ValueError:
        print("Error: ingresá un número del 1 al 5.")
        return None