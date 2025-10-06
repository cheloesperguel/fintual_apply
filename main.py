from portfolio import Portfolio
from stock import Stock




def rebalance_example():
    
    portfolio = Portfolio()
    
    stocks = [
        Stock("AAPL", 175000),    
        Stock("GOOGL", 285000),
        Stock("MSFT", 420750),
        Stock("TSLA", 240000)
    ]
    
    print(f"\nStocks disponibles:")
    for stock in stocks:
        print(f"   {stock.formatted_price()}")
    
    portfolio.buy_stock_quantity(stocks[0], 1.0)  
    portfolio.buy_stock_quantity(stocks[1], 1.0)

    print(f"\nPortfolio inicial:")
    for symbol, stock_info in portfolio.stocks.items():
        print(f"   {symbol}: {stock_info['quantity']:.3f} acciones ({portfolio.format_currency(stock_info['stock'].currentPrice())})")
    
    portfolio.allocate_stock(stocks[0], 25.0)
    portfolio.allocate_stock(stocks[1], 25.0)
    portfolio.allocate_stock(stocks[2], 30.0)
    portfolio.allocate_stock(stocks[3], 20.0)
    
    print(f"\nEstrategia objetivo:")
    for symbol, allocation in portfolio.get_all_allocations().items():
        print(f"   {symbol}: {allocation['target_percentage']:.1f}%")
        
    print(f"\nEjecutando rebalanceo...")
    portfolio.rebalance()
    
    print(f"\nRebalanceo completado!")



if __name__ == "__main__":

    rebalance_example()
