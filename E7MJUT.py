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
catalogo = []
#Mostrar mensaje de bienvenida
print("Bienvenido al Sistema de Menú de biblioteca\n")

# bucle principal del sistema
while True:
    # Mostramos las opciones del menú principal
    print("nSeleccione una opción:")
    print("1. Agregar un libro")
    print("2. Eliminar un libro")
    print("3. Mostrar catalogo de libros")
    print("4. Salir")

    # Solicita la opcion del usuario
    opciones = input("Ingrese el número de la opción deseada: ")

    # Opción 1: Agregar un libro
    if opciones == "1":
        libro= input("Ingrese el nombre del libro a agragar: "). strip()
        catalogo.append(libro)
        print (f"✅ plato '{libro}agraga catalogo: \n.")

    # Opción 2: Eliminar un plato
    elif opciones == "2":
        libro = input("Ingrese el nombre del libro a eliminar: ").strip()
        if libro in catalogo:
            catalogo.remove(libro)
            print(f"🚮 Plato '{libro}'rliminando del catalogo,")
        else:
            print(f"⚠️ El libro '{libro}' no se encuentra en el inventario.")

            #opcion 3: # Mostrar el menu actual
    elif opciones == "3":
        if len(catalogo) == 0:
            print(" 📨El catalog esta vacio no hya libros registrados .")
        else:
            print("\n catalogo libro : ")
            for i, libro in enumerate(catalogo, start=1):
                print(f"{i}. {libro}")

    # Opción 4: Salir del programa
    elif opciones == "4":
        print("👋 grasia por usar el sistema. ¡hata pronto!")
        break

    # Si el usuario escribe una opción inválida
    else:
        print("❌ Opcion invalida. Por favor ingrese un numero del 1 al 4.")

