def validar_datos(nombre, edad, correo):
    try:
        # Validar nombre
        if not isinstance(nombre, str) or nombre.strip() == "":
            raise ValueError("El nombre no puede estar vacío y debe ser texto.")

        # Validar edad
        if not isinstance(edad, int) or edad <= 0:
            raise ValueError("La edad debe ser un número entero mayor que cero.")

        # Validar correo
        if "@" not in correo:
            raise ValueError("El correo debe contener el símbolo '@'.")

        print("Datos registrados correctamente.")

    except ValueError as ve:
        print(f"Error de valor: {ve}")

    except TypeError as te:
        print(f"Error de tipo: {te}")

    except ZeroDivisionError:
        print("Error matemático inesperado (división entre cero).")

    except Exception as e:
        print(f"Error inesperado: {e}")

    finally:
        print("Validación finalizada.\n")

def interactuar_consola():
    print("=== SISTEMA DE VALIDACIÓN DE DATOS ===")
    print("Escribe 'salir' en cualquier momento para terminar.\n")

    while True:
        nombre = input("Ingresa tu nombre: ")
        if nombre.lower() == "salir":
            break

        try:
            edad_input = input("Ingresa tu edad: ")
            if edad_input.lower() == "salir":
                break
            edad = int(edad_input)  # lanza Error si no es un número

            correo = input("Ingresa tu correo electrónico: ")
            if correo.lower() == "salir":
                break

            validar_datos(nombre, edad, correo)

        except ValueError:
            print("La edad debe ser un número entero.")
        finally:
            print("------")

    print("\n Programa finalizado. Gracias por usar el validador.")

if __name__ == "__main__":
    interactuar_consola()
