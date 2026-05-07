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
# funciones para calcular horas totales trabajadas
def calcular_horas_totales (lunes, martes, miercoles,jueves, viernes):
    #suma las horas de cada dia y guarda en la variable total
    total = lunes + martes + miercoles + jueves + viernes
    return total # devuelve la suma
# solicitamos horas trabajadas por cada dia de lunes a viernes
lunes = float(input("😜ingrese las horas trabadas el lunes"))
martes = float(input("😊ingrese las horas trabadas el martes"))
miercoles = float(input("😁ingrese las horas trabadas el miercoles"))
jueves= float(input("👌ingrese las horas trabadas el jueves"))
viernes = float(input("😎ingrese las horas trabadas el viernes"))

# llamamos a la funcion con los datos ingresados
total_semana = calcular_horas_totales(lunes, martes, miercoles, jueves, viernes)

# mostramos el total de horas al usuario
print("🔹total de horas trabajadas en la semana ", total_semana)