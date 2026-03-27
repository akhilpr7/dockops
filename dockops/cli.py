import click
from rich.console import Console
from dockops.commands import clean, ports, health

console = Console()

@click.group()
@click.version_option(version="0.1.0", prog_name="dockops")
def main():
    """
    \b
    ██████╗  ██████╗  ██████╗██╗  ██╗  ██████╗ ██████╗ ███████╗
    ██╔══██╗██╔═══██╗██╔════╝██║ ██╔╝ ██╔═══██╗██╔══██╗██╔════╝
    ██║  ██║██║   ██║██║     █████╔╝  ██║   ██║██████╔╝███████╗
    ██║  ██║██║   ██║██║     ██╔═██╗  ██║   ██║██╔═══╝ ╚════██║
    ██████╔╝╚██████╔╝╚██████╗██║  ██╗ ╚██████╔╝██║     ███████║
    ╚═════╝  ╚═════╝  ╚═════╝╚═╝  ╚═╝  ╚═════╝ ╚═╝     ╚══════╝ 

    A developer CLI for common Docker tasks.
    """
    pass

main.add_command(clean.run, name="clean")
main.add_command(ports.run, name="ports")
main.add_command(health.run, name="health")