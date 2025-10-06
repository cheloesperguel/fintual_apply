class Stock:
    
    def __init__(self, symbol, price):
        self.symbol = symbol
        self.price = price
        
    
    #Se cambió el objetivo de este método para que retorne el precio actual, en lugar de recibir y setear un nuevo precio
    def currentPrice(self):
        '''
        Retorna el precio actual de la acción
        '''
        return self.price
    
    #updatePrice me parece un nombre mas adecuado para setear un nuevo precio
    def updatePrice(self, new_price):
        """
        Actualiza el precio de la acción
        
        Args:
            new_price: Nuevo precio a asignar
        
        """
        self.price = new_price
    
    def formatted_price(self):
        """
        Retorna el precio formateado en moneda chilena
        """
        return f"$ {self.price:,.{0}f}".replace(",", ".")
    
    def __str__(self):
        return f"{self.symbol}: {self.formatted_price()}"