import click
import docker
from rich.console import Console
from rich.table import Table

console = Console()

STATUS_STYLE = {
    "running": "[bold green]● running[/bold green]",
    "exited": "[bold red]✘ exited[/bold red]",
    "paused": "[bold yellow]⏸ paused[/bold yellow]",
    "restarting": "[bold blue]↺ restarting[/bold blue]",
    "dead": "[bold red]✘ dead[/bold red]",
}


@click.command()
@click.option("--all", "-a", "show_all", is_flag=True, help="Show stopped containers too")
def run(show_all):
    """Show health status of all running containers."""

    try:
        client = docker.from_env()
    except docker.errors.DockerException:
        console.print("[bold red]✘ Docker is not running. Please start Docker first.[/bold red]")
        return

    containers = client.containers.list(all=show_all)

    if not containers:
        console.print("[yellow]No containers found.[/yellow]")
        return

    table = Table(title="Container Health Status", show_header=True, header_style="bold cyan")
    table.add_column("Container", style="white", no_wrap=True)
    table.add_column("Image", style="dim")
    table.add_column("Status", no_wrap=True)
    table.add_column("Uptime", style="cyan")
    table.add_column("CPU %", justify="right", style="yellow")
    table.add_column("Memory", justify="right", style="magenta")

    for container in containers:
        name = container.name
        image = container.image.tags[0] if container.image.tags else container.image.short_id
        status = container.status
        status_display = STATUS_STYLE.get(status, f"[dim]{status}[/dim]")

        # Get uptime from status string e.g. "Up 2 hours"
        uptime = container.attrs.get("Status", "-")

        # Get stats (only for running containers)
        cpu_display = "-"
        mem_display = "-"

        if status == "running":
            try:
                stats = container.stats(stream=False)
                cpu_delta = stats["cpu_stats"]["cpu_usage"]["total_usage"] - \
                            stats["precpu_stats"]["cpu_usage"]["total_usage"]
                system_delta = stats["cpu_stats"]["system_cpu_usage"] - \
                               stats["precpu_stats"]["system_cpu_usage"]
                num_cpus = stats["cpu_stats"].get("online_cpus", 1)
                if system_delta > 0:
                    cpu_pct = (cpu_delta / system_delta) * num_cpus * 100.0
                    cpu_display = f"{cpu_pct:.1f}%"

                mem_usage = stats["memory_stats"].get("usage", 0)
                mem_limit = stats["memory_stats"].get("limit", 1)
                mem_mb = mem_usage / (1024 * 1024)
                mem_display = f"{mem_mb:.1f} MB"
            except Exception:
                pass

        table.add_row(name, image, status_display, uptime, cpu_display, mem_display)

    console.print()
    console.print(table)
