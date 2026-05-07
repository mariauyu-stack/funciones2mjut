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
# funcion para conectar tres proyectos en una sola cadena
def concatenar_proyecto (p1, p2, p3):
    resultado =p1 + " | " + p2 + " | " + p3 # separa con |
    return resultado # devuelve la cadena combinada
# solicitamos los nombres de tres proyectos
proyecto1 = input(" 📽️nombre del proyecto 1:")
proyecto2 = input(" ‍🌾nombre del proyecto 2:")
proyecto3 = input(" 👨‍🏫nombre del proyecto 3:")

# llamamos a la funcion para cambiar los nombres
lista = concatenar_proyecto(proyecto1, proyecto2, proyecto3)

# mostramos la lista de proyectos en uma sola linea
print("🔹 proyectos activos:", lista)