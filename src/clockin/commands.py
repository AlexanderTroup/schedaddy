import typer
from typing_extensions import Annotated
from datetime import datetime


def clock_in(
    force: Annotated[
        bool,
        typer.Option(
            help="force time update for if user accidentally clocked in already"
        ),
    ] = False,
):
    now = datetime.now()
    dateNow = now.strftime("%Y-%m-%d")
    timeNow = now.strftime("%H:%M")
    print(f"Clocking in on {dateNow} at {timeNow}")


def clock_out():
    print(
        "Clocking out(though not really because this method hasn't been implemented yet)"
    )


# gives an example of how to define arguments with Typer
def example_greet(
    name: Annotated[
        str,
        typer.Argument(
            help="The (last, if --title is given) name of the person to greet"
        ),
    ] = "",
    title: Annotated[
        str, typer.Option(help="The preferred title of the person to greet")
    ] = "",
    doctor: Annotated[
        bool, typer.Option(help="Whether the person is a doctor (MD or PhD)")
    ] = False,
    count: Annotated[int, typer.Option(help="Number of times to greet the person")] = 1,
):
    greeting = "Greetings, "
    if doctor and not title:
        title = "Dr."
    if not name:
        if title:
            name = title.lower().rstrip(".")
        else:
            name = "friend"
    if title:
        greeting += f"{title} "
    greeting += f"{name}!"
    for i in range(0, count):
        print(greeting)


def add_one(number):
    return
