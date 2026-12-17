from typer import Typer

app = Typer()


@app.command()
def transpile(path: str) -> None:
    ...

if __file__ == "__main__":
    app()