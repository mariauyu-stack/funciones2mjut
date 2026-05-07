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
# funcion para mostrar una lsita de tarea asignadas
def mostrar_tareas (t1 ,t2, t3, t4):
    # une cada tarea en formato de lsita
    resumen = " tareas asiganadas: \n = " + t1 + "\n = " + t2 + "\n = " + t4 + "\n = "  + t4
    return resumen # devuelev el resumen completo

# solicitamos al usuario cuatro tareas
tarea1 = input( "📕ingrese tarea 1: ")
tarea2 = input( "📘ingrese tarea 2: ")
tarea3 = input( "📗ingrese tarea 3: ")
tarea4 = input( "📙ingrese tarea 4: ")

# obtenemos el resumen usando la funcion
resultado = mostrar_tareas(tarea1, tarea2, tarea3, tarea4)

# mostramos las tareas
print("🔹 resumen de la tarea : \n" + resultado)

