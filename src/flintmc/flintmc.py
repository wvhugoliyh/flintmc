import typer

app = typer.Typer()


@app.command()
def transpile(path: str) -> None:
    ...

if __name__ == "__main__":
    app()