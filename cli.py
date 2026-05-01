import typer
from bot.client import get_client
from bot.order import place_order
from bot.validator import validate_order
from bot.logging_config import setup_logger

app = typer.Typer()
trade_app = typer.Typer()
app.add_typer(trade_app, name="trade")


@trade_app.command()
def execute(
    symbol: str = typer.Argument(...),
    side: str = typer.Argument(...),
    order_type: str = typer.Argument(...),
    quantity: float = typer.Option(..., "--quantity", "-q"),
    price: float = typer.Option(None, "--price", "-p"),
):
    setup_logger()

    try:
        validate_order(symbol, side, order_type, quantity, price)
        client = get_client()

        print("\n--- Order Summary ---")
        print(symbol, side, order_type, quantity, price)

        response = place_order(client, symbol, side, order_type, quantity, price)

        print("\n--- Order Response ---")
        print(response)

        print("\n✅ Order placed successfully!")

    except Exception as e:
        print(f"\n❌ Error: {e}")


if __name__ == "__main__":
    app()