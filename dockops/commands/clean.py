import click
import docker
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()


@click.command()
@click.option("--force", "-f", is_flag=True, help="Skip confirmation prompt")
def run(force):
    """Remove stopped containers, dangling images, and unused volumes."""

    if not force:
        click.confirm(
            "This will remove stopped containers, dangling images, and unused volumes. Continue?",
            abort=True,
        )

    try:
        client = docker.from_env()
    except docker.errors.DockerException:
        console.print("[bold red]✘ Docker is not running. Please start Docker first.[/bold red]")
        return

    table = Table(title="Cleanup Summary", show_header=True, header_style="bold cyan")
    table.add_column("Resource", style="white")
    table.add_column("Result", style="green")

    # Remove stopped containers
    result = client.containers.prune()
    deleted = result.get("ContainersDeleted") or []
    table.add_row("Stopped Containers", f"{len(deleted)} removed")

    # Remove dangling images
    result = client.images.prune()
    deleted = result.get("ImagesDeleted") or []
    table.add_row("Dangling Images", f"{len(deleted)} removed")

    # Remove unused volumes
    result = client.volumes.prune()
    deleted = result.get("VolumesDeleted") or []
    table.add_row("Unused Volumes", f"{len(deleted)} removed")

    # Remove unused networks
    result = client.networks.prune()
    deleted = result.get("NetworksDeleted") or []
    table.add_row("Unused Networks", f"{len(deleted)} removed")

    console.print()
    console.print(table)
    console.print(Panel.fit("[bold green]✔ Docker cleanup complete![/bold green]", border_style="green"))
