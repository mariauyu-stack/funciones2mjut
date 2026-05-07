# MJUT
# FUNCION QUE GENERA UN CORREO INSTITUCIONAL CON FORMATO NOMBRE,APELLIDO@DOMINIO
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
def generar_correo (nombre, apellido, dominio):
    # convierte todo a minuscula y construye el correo
    correo = nombre.lower() + "." + apellido.lower() + "@" + dominio.lower()
    return correo # devuelve el correo final

# solicitamos datos al usuario
nombre = input(" 📧ingrese su nombre: ")
apellido = input ("📯ingrese su apellido: ")
dominio = input("📨ingrese el domicilio de la empresa (ej: empresa.com): ")

# generamos el correo usando la funcion
correo_final = generar_correo (nombre, apellido, dominio)

# mostramos el correo resuktante
print("🔹 su correo institucional es: ", correo_final)