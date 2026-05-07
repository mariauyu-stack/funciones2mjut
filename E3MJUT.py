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
# FUNCI0NES QUE CALCULA EL PAGO MULTIPLICADNDO HORAS X TARIFA
from E1MJUT import calcular_horas_totales


def calcular_pago (horas, tarifa):
    total = horas * tarifa # realiza el calculo
    return total # devuelve el pago calculado

# solicitamos cantida de horas trabajadas
horas = float(input(" 🕛ingrese cantidad de horas trabajada: "))

# solicitamos tarifa por hora
tarifa= float (input("🈶ingrese tarifa por hora: "))

# llamamos a la funcion para obtener el pago total
pago = calcular_pago(horas, tarifa)

# mostrar el pago total añ usuario
print("🔹el pago total es: Q", pago)