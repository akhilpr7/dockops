import click
import docker
from rich.console import Console
from rich.table import Table

console = Console()


@click.command()
def run():
    """Show all ports in use and which container owns them."""

    try:
        client = docker.from_env()
    except docker.errors.DockerException:
        console.print("[bold red]✘ Docker is not running. Please start Docker first.[/bold red]")
        return

    containers = client.containers.list()

    if not containers:
        console.print("[yellow]No running containers found.[/yellow]")
        return

    table = Table(title="Docker Port Mappings", show_header=True, header_style="bold cyan")
    table.add_column("Container", style="white")
    table.add_column("Image", style="dim")
    table.add_column("Host Port", style="bold yellow")
    table.add_column("Container Port", style="green")
    table.add_column("Protocol", style="cyan")

    for container in containers:
        ports = container.ports
        name = container.name
        image = container.image.tags[0] if container.image.tags else container.image.short_id

        if not ports:
            table.add_row(name, image, "-", "-", "-")
            continue

        for container_port, bindings in ports.items():
            port_num, protocol = container_port.split("/") if "/" in container_port else (container_port, "tcp")
            if bindings:
                for binding in bindings:
                    host_port = binding.get("HostPort", "-")
                    table.add_row(name, image, host_port, port_num, protocol)
            else:
                table.add_row(name, image, "not bound", port_num, protocol)

    console.print()
    console.print(table)
