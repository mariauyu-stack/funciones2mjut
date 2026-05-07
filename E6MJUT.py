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
menu = []
#Mostrar mensaje de bienvenida
print("Bienvenido al Sistema de Menú de Restaurante\n")

# Iniciamos un bucle infinito que solo se rompera cuando el usuario elija salir
while True:
    # Mostramos las opciones del menú principal
    print("nSeleccione una opción:")
    print("1. Agregar un plato")
    print("2. Eliminar un plato")
    print("3. Mostrar el menú actual")
    print("4. Salir")

    # Solicitamos al usuario que ingrese su opción
    opciones = input("Ingrese el número de la opción deseada: ")

    # Opción 1: Agregar un plato
    if opciones == "1":
        nuevo_plato = input("Ingrese el nombre del plato a agregar: ") . strip()
        menu. append(nuevo_plato)
        print (f"✅ plato '{nuevo_plato}'agregado correctamente al menu.")


    # Opción 2: Eliminar un plato
    elif opciones == "2":
        eliminar_plato = input("Ingrese el nombre del plato a eliminar: ").strip()
        if eliminar_plato in menu:
            menu. remove(eliminar_plato)
            print(f"🚮 Plato '{eliminar_plato}'rliminando del menu,")
        else:
            print(f"⚠️ El plato '{eliminar_plato}' no se encuentra en el menú.")

            #opcion 3: # Mostrar el menu actual
    elif opciones == "3":
        if len(menu) == 0:
            print(" 📨El menú está vacío. No hay platos registrados.")
        else:
            print("\n🍽️ Menú del Restaurante : ")
            for idx, plato in enumerate(menu, start=1):
                print(f"{idx}. {plato}")

    # Opción 4: Salir del programa
    elif opciones == "4":
        print("👋 grasia por usar el sistema. ¡hata pronto!")
        break  # Rompemos el bucle while para salir del programa

    # Si el usuario escribe una opción inválida
    else:
        print("❌ Opcion invalida. Por favor ingrese un numero del 1 al 4.")



