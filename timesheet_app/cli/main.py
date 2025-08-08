import asyncio
from services.timesheet_service import fetch_and_process_employees
import click


class TimesheetCLI:
    def __init__(self):
        pass

    def hello(self, name: str):
        """Simple greeting command."""
        click.echo(f"Hello, {name}!")


cli_obj = TimesheetCLI()


@click.group()
def cli():
    """Timesheet CLI Application"""
    pass


@cli.command()
@click.argument('name')
def hello(name):
    """Greet the user by name."""
    cli_obj.hello(name)


@cli.command()
@click.option(
    '--status',
    type=click.Choice(['active', 'inactive']),
    default=None,
    help='Filter employees by status.'
    )
@click.option(
    '--export',
    type=click.Path(),
    default=None,
    help='Path to export JSON file.'
)
def fetch_employees(status, export):
    """Fetch and process employees using async workers."""
    asyncio.run(fetch_and_process_employees(status=status, export=export))
