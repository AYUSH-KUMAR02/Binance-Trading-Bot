import typer
from rich import print
from bot.orders import place_order

app = typer.Typer()

@app.command()
def order(
    symbol: str = typer.Option(None, help="Trading symbol (e.g., BTCUSDT)"),
    side: str = typer.Option(None, help="BUY or SELL"),
    order_type: str = typer.Option(None, help="MARKET or LIMIT"),
    quantity: float = typer.Option(None, help="Order quantity"),
    price: float = typer.Option(None, help="Price (required for LIMIT)")
):
    if not symbol:
        symbol = typer.prompt("Enter symbol (e.g., BTCUSDT)")

    if not side:
        side = typer.prompt("Enter side (BUY/SELL)")

    if not order_type:
        order_type = typer.prompt("Enter order type (MARKET/LIMIT)")

    if not quantity:
        quantity = float(typer.prompt("Enter quantity"))

    if order_type.upper() == "LIMIT" and not price:
        price = float(typer.prompt("Enter price"))

    print("\n[bold cyan]Order Summary:[/bold cyan]")
    print(f"Symbol: {symbol}")
    print(f"Side: {side}")
    print(f"Type: {order_type}")
    print(f"Quantity: {quantity}")
    if price:
        print(f"Price: {price}")

    result = place_order(symbol, side, order_type, quantity, price)

    if result["success"]:
        data = result["data"]

        status = data["status"]

        if status == "FILLED":
            print("\n[bold green]✅ Order Filled Successfully[/bold green]")
        elif status == "NEW":
            print("\n[bold yellow]⏳ Order Placed (Pending Execution)[/bold yellow]")
        else:
            print(f"\n[bold cyan]ℹ️ Order Status: {status}[/bold cyan]")

    else:
        print("\n[bold red]✕ Order Failed[/bold red]")
        print(f"Error: {result['error']}")

@app.command()
def cancel(
    symbol: str = typer.Option(..., "--symbol", help="Trading symbol"),
    order_id: int = typer.Option(..., "--order-id", help="Order ID"),
):
    from bot.orders import cancel_order

    result = cancel_order(symbol, order_id)

    if result["success"]:
        print("\n[bold green]✅ Order Cancelled Successfully[/bold green]")
        print(f"Order ID: {order_id}")
    else:
        print("\n[bold red]❌ Cancel Failed[/bold red]")
        print(f"Error: {result['error']}")
if __name__ == "__main__":
    app()