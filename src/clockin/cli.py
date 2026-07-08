import typer

from .commands import greet, clock_in

app = typer.Typer()
app.command()(greet)
app.command()(clock_in)


if __name__ == "__main__":
    app()
