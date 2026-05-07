# MJUT
import pyfiglet
from colorama import init, Fore, Back, Style


init()
titulo = pyfiglet.figlet_format("MariaJose")

print(Fore.CYAN + titulo + Style.RESET_ALL)

print(Fore.MAGENTA+ "Texto en color rojo")
from rich.console import Console

console = Console()

console.print("👤 [bold cyan]Nombre:[/bold cyan] Carlos")
console.print("🎂 [green]Edad:[/green] 20")
console.print("✅ [bold]Proceso completado[/bold]")
# LISTA VACIA REPRESENTA EL MENU DEL RESTAURANTE
invetario = []
#Mostrar mensaje de bienvenida
print(" 🔨Bienvenido al Sistema de getion de ferreteria\n")

# bucle principal del sistema
while True:
    # Mostramos las opciones del menú principal
    print("nSeleccione una opción:")
    print("1. Agregar producto")
    print("2. Eliminar producto")
    print("3. Mostrar invetario")
    print("4. Salir")

    # Solicita la opcion del usuario
    opciones = input("Ingrese el número de la opción deseada: ")

    # Opción 1: Agregar un libro
    if opciones == "1":
        producto= input("Ingrese el nombre del producto a agragar: "). strip()
        invetario.append(producto)
        print (f"✅ producto '{producto}agraga el inventario: \n.")

    # Opción 2: Eliminar un plato
    elif opciones == "2":
        producto = input("Ingrese el nombre del producto a eliminar: ").strip()
        if producto in invetario:
            invetario.remove(producto)
            print(f"📦 producto '{producto}'eliminando del inventario,")
        else:
            print(f"⚠️ El producto '{producto}' no se encuentra en el inventario.")

            #opcion 3: # Mostrar el menu actual
    elif opciones == "3":
        if len(invetario) == 0:
            print(" 📨El inventario esta vacio no hya productos registrados .")
        else:
            print("\n invetario actual : ")
            for i, producto in enumerate(invetario, start=1):
                print(f"{i}. {producto}")

    # Opción 4: Salir del programa
    elif opciones == "4":
        print("👷‍♂️ grasia por usar el sistema. ¡hata pronto!")
        break

    # Si el usuario escribe una opción inválida
    else:
        print("❌ Opcion invalida. Por favor ingrese un numero del 1 al 4.")
