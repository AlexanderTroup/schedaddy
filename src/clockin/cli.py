import typer

from .commands import clock_in, clock_out

app = typer.Typer()
app.command()(clock_in)
app.command()(clock_out)

if __name__ == "__main__":
    app()
