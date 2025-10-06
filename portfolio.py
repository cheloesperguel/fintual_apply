
from stock import Stock
from config import (
    DEFAULT_TOLERANCE
)

class Portfolio:
    
    def __init__(self):
        
        #Se define allocatedStocks como diccionario para busqueda, eliminacion, lectura y guardado O(1) 
        #se asume que el symbol será unico por ende funciona perfecto como key de diccionario 
        self.allocatedStocks = {}
        
        #Stocks actuales en el portfolio con cantidades compradas (permite cantidades no enteras).
        #También es un diccionario para acceso, eliminacion, lectura y guardado O(1) 
        self.stocks = {}

    def buy_stock_amount(self, stock, invested_amount):
        """
        Compra un stock por monto de dinero específico
        
        Args:
            stock: Stock a comprar
            invested_amount: Cantidad de dinero a invertir
            
        Returns:
            Cantidad de acciones compradas
        """
        self._is_positive_amount(invested_amount, "El monto a invertir")
        
        current_price = stock.currentPrice()
        quantity_to_buy = invested_amount / current_price
        
        self.buy_stock_quantity(stock, quantity_to_buy)
        return quantity_to_buy
    
    def buy_stock_quantity(self, stock, quantity):
        """
        Compra una cantidad específica de acciones
        
        Args:
            stock: Objeto Stock a comprar
            quantity: Cantidad de acciones a comprar (float)
            
        Returns:
            Monto total invertido
        """
        self._is_positive_amount(quantity, "La cantidad")
        
        current_price = stock.currentPrice()
        total_cost = quantity * current_price
        
        symbol = stock.symbol
        
        if symbol in self.stocks:
            old_quantity = self.stocks[symbol]['quantity']
            new_quantity = old_quantity + quantity
            
            self.stocks[symbol]['quantity'] = new_quantity
        else:
            self.stocks[symbol] = {
                'stock': stock,
                'quantity': quantity
            }
        
        return total_cost
        
    def sell_stock_amount(self, symbol, amount_to_sell):
        """
        Vende un monto específico de un stock
        
        Args:
            symbol: Símbolo del stock a vender
            amount_to_sell: Monto en dinero a obtener de la venta
            
        Returns:
            Cantidad de acciones vendidas
        """
        stock_info = self._stock_exists(symbol)
        current_price = stock_info['stock'].currentPrice()
        current_value = stock_info['quantity'] * current_price
        
        if amount_to_sell > current_value:
            raise ValueError(f"No puedes vender más de lo que tienes. Valor actual: {self.format_currency(current_value)}")
        
        sell_ratio = amount_to_sell / current_value
        quantity_to_sell = stock_info['quantity'] * sell_ratio
        
        actual_amount_received = self.sell_stock_quantity(symbol, quantity_to_sell)
        return actual_amount_received
    
    def sell_stock_quantity(self, symbol, quantity_to_sell):
        """
        Vende una cantidad específica de acciones
        
        Args:
            symbol: Símbolo del stock a vender
            quantity_to_sell: Cantidad de acciones a vender
            
        Returns:
            Monto obtenido de la venta
        """
        stock_info = self._stock_exists(symbol)
        
        if quantity_to_sell > stock_info['quantity']:
            raise ValueError(f"No puedes vender más acciones de las que tienes. Tienes: {stock_info['quantity']:.3f}")
        
        current_price = stock_info['stock'].currentPrice()
        sale_amount = quantity_to_sell * current_price
        
        self.stocks[symbol]['quantity'] = stock_info['quantity'] - quantity_to_sell
        
        return sale_amount

    def allocate_stock(self, stock, target_percentage):
        """
        Asigna un stock al portfolio con su porcentaje objetivo de la estrategia
        
        Args:
            stock: El objeto Stock a asignar
            target_percentage: El porcentaje objetivo (0-100) que debe representar este stock
        """
        self.allocatedStocks[stock.symbol] = {
            'stock': stock,
            'target_percentage': target_percentage
        }

    def update_stock_target_percentage(self, stock, new_target_percentage):
        """
        Actualiza el porcentaje objetivo de un stock ya asignado
        
        Args:
            stock: El objeto Stock a actualizar
            new_target_percentage: El nuevo porcentaje objetivo (0-100)
        """
        if stock.symbol in self.allocatedStocks:
            self.allocatedStocks[stock.symbol]['target_percentage'] = new_target_percentage
        else:
            raise ValueError("Stock not allocated in portfolio")
    
    def get_all_allocations(self):
        """
        Obtiene todas las asignaciones de stocks con sus porcentajes objetivo
        
        Returns:
            Diccionario con todas las asignaciones {symbol: {'stock': stock_obj, 'target_percentage': float}}
        """
        return self.allocatedStocks.copy()
    
    def validate_allocations(self):
        """
        Valida que la suma de todos los porcentajes objetivo sea 100%
        
        Returns:
            True si la suma es 100%, False en caso contrario
        """
        total_percentage = sum(allocation['target_percentage'] for allocation in self.allocatedStocks.values())
        return abs(total_percentage - 100.0) < 0.01  # Tolerancia para errores de punto flotante
    
    def get_total_portfolio_value(self):
        """
        Calcula el valor total del portfolio basado en los stocks
        
        Returns:
            Valor total del portfolio
        """
        total_value = 0
        for stock_info in self.stocks.values():
            current_price = stock_info['stock'].currentPrice()
            stock_value = stock_info['quantity'] * current_price
            total_value += stock_value
        return total_value
    
    def get_stock_info(self, symbol):
        """
        Obtiene información detallada de un stock
        
        Args:
            symbol: Símbolo del stock
            
        Returns:
            Diccionario con información del stock
        """
        if symbol not in self.stocks:
            return None
        
        stock_info = self.stocks[symbol]
        current_price = stock_info['stock'].currentPrice()
        current_value = stock_info['quantity'] * current_price
        
        return {
            'symbol': symbol,
            'quantity': stock_info['quantity'],
            'current_price': current_price,
            'current_value': current_value
        }
    
    def format_currency(self, amount):
        """
        Formatea un monto en formato CLP con separadores de miles
        """

        return f"$ {amount:,.{0}f}".replace(",", ".")

    def get_current_stocks_summary(self):
        """
        Obtiene resumen de todos los stocks actuales
        
        Returns:
            Diccionario {symbol: cantidad_acciones}
        """
        return {symbol: stock_info['quantity'] for symbol, stock_info in self.stocks.items()}
    
    def get_current_allocations_percentage(self):
        """
        Calcula los porcentajes actuales de cada stock en el portfolio
        
        Returns:
            Diccionario {symbol: current_percentage}
        """
        total_value = self.get_total_portfolio_value()
        if total_value == 0:
            return {}
        
        return {
            symbol: (stock_info['quantity'] * stock_info['stock'].currentPrice() / total_value) * 100
            for symbol, stock_info in self.stocks.items()
        }
    
    def _calculate_actions(self):
        """
        Calcula las acciones necesarias para rebalancear el portfolio
        Usa la tolerancia definida en la configuración
        
        Returns:
            Diccionario con las acciones de rebalanceo necesarias
        """
        if not self.validate_allocations():
            raise ValueError("Las asignaciones objetivo no suman 100%")
        
        current_allocations = self.get_current_allocations_percentage()
        total_portfolio_value = self.get_total_portfolio_value()
        actions = {}
        
        for symbol, allocation_info in self.allocatedStocks.items():
            target_percentage = allocation_info['target_percentage']
            current_percentage = current_allocations.get(symbol, 0)
            
            current_value = (self.stocks[symbol]['quantity'] * self.stocks[symbol]['stock'].currentPrice() 
                           if symbol in self.stocks else 0)
                
            diff = target_percentage - current_percentage
            
            require_adjustment = abs(diff) > DEFAULT_TOLERANCE
            
            if require_adjustment:
                # Calcular valor objetivo y diferencia en dinero
                target_value = (target_percentage / 100) * total_portfolio_value
                value_difference = target_value - current_value
                
                if value_difference > 0:
                    # Necesita comprar
                    stock_obj = allocation_info['stock']
                    current_price = stock_obj.currentPrice()
                    if current_price == 0:
                        continue  
                    quantity_to_buy = value_difference / current_price
                    
                    actions[symbol] = {
                        'action': 'buy',
                        'amount': abs(value_difference),
                        'quantity': quantity_to_buy,
                        'reason': f'Subponderado por {abs(diff):.2f}%'
                    }
                else:
                    # Necesita vender
                    quantity_to_sell = abs(value_difference) / self.stocks[symbol]['stock'].currentPrice() if symbol in self.stocks else 0
                    
                    actions[symbol] = {
                        'action': 'sell',
                        'amount': abs(value_difference),
                        'quantity': quantity_to_sell,
                        'reason': f'Sobreponderado por {abs(diff):.2f}%'
                    }
        
        return actions
    
    def rebalance(self):
        """
        Rebalancea el portfolio según las asignaciones objetivo
        Usa la tolerancia definida en la configuración
        
        Args:
            execute: Si True, ejecuta las transacciones. Si False, solo muestra lo que haría
        
        Returns:
            Diccionario con las acciones de rebalanceo ejecutadas o planificadas
        """
        self._show_analysis()

        actions = self._calculate_actions()
        
        if not actions:
            print(f"\nPortfolio está balanceado dentro de la tolerancia de {DEFAULT_TOLERANCE}%")
            return {}
        
        self._show_planned_actions(actions)
        
        self._execute_actions(actions)
        print("\nRebalanceo ejecutado!")
        self._show_portfolio_summary()
        
        return actions
    
    def _show_analysis(self):
        """Muestra el análisis del estado actual vs objetivo"""
        current_allocations = self.get_current_allocations_percentage()
        current_stocks = self.get_current_stocks_summary()
        total_portfolio_value = self.get_total_portfolio_value()
        
        print("=== ANÁLISIS DE REBALANCEO ===")
        print(f"Valor total del portfolio: {self.format_currency(total_portfolio_value)}")
        print(f"Tolerancia configurada: {DEFAULT_TOLERANCE}%")
        print()
        
        print("ESTADO ACTUAL vs OBJETIVO:")
        print(f"{'Stock':<10} {'Cantidad':<12} {'Valor Actual':<15} {'Actual%':<10} {'Objetivo%':<10} {'Diferencia':<12}")
        print("-" * 85)
        
        for symbol, allocation_info in self.allocatedStocks.items():
            target_percentage = allocation_info['target_percentage']
            current_percentage = current_allocations.get(symbol, 0)
            current_quantity = current_stocks.get(symbol, 0)
            
            current_value = (self.stocks[symbol]['quantity'] * self.stocks[symbol]['stock'].currentPrice() 
                           if symbol in self.stocks else 0)
                
            diff = target_percentage - current_percentage
            
            print(f"{symbol:<10} {current_quantity:<12.3f} {self.format_currency(current_value):<15} {current_percentage:>7.2f}% {target_percentage:>8.2f}% {diff:>+9.2f}%")
    
    def _show_planned_actions(self, actions):
        """Muestra las acciones planificadas"""
        print(f"\nACCIONES DE REBALANCEO NECESARIAS:")
        print(f"{'Stock':<10} {'Acción':<8} {'Monto':<15} {'Cantidad':<12} {'Razón':<30}")
        print("-" * 85)
        
        for symbol, action in actions.items():
            action_text = "COMPRAR" if action['action'] == 'buy' else "VENDER"
            monto_formatted = self.format_currency(action['amount'])
            
            print(f"{symbol:<10} {action_text:<8} {monto_formatted:<15} {action['quantity']:<12.3f} {action['reason']:<30}")
    
    def _execute_actions(self, actions):
        """Ejecuta las acciones de rebalanceo"""
        
        print(f"\nEJECUTANDO ACCIONES...")
        
        for symbol, action in actions.items():
            if action['action'] == 'sell':
                try:
                    amount_received = self.sell_stock_amount(symbol, action['amount'])
                    quantity_sold = action['quantity']
                    print(f"   {symbol}: Vendido {quantity_sold:.3f} acciones por {self.format_currency(amount_received)}")
                except Exception as e:
                    print(f"   {symbol}: Error al vender - {str(e)}")
        
        for symbol, action in actions.items():
            if action['action'] == 'buy':
                try:
                    if symbol in self.allocatedStocks:
                        stock_obj = self.allocatedStocks[symbol]['stock']
                        quantity_bought = self.buy_stock_amount(stock_obj, action['amount'])
                        print(f"   {symbol}: Comprado {quantity_bought:.3f} acciones por {self.format_currency(action['amount'])}")
                except Exception as e:
                    print(f"   {symbol}: Error al comprar - {str(e)}")
    
    def _is_positive_amount(self, amount, param_name):
        """Valida que un monto sea positivo"""
        if amount <= 0:
            raise ValueError(f"{param_name} debe ser mayor que 0")
    
    def _stock_exists(self, symbol):
        """Valida que un stock exista en el portfolio"""
        if symbol not in self.stocks:
            raise ValueError(f"No tienes stock en {symbol}")
        return self.stocks[symbol]

    def _show_portfolio_summary(self):
        """Muestra un resumen completo del portfolio"""
        print(f"\nRESUMEN DEL PORTFOLIO:")
        print(f"{'Stock':<10} {'Cantidad':<12} {'Valor Actual':<15} {'% Portfolio':<12}")
        print("-" * 60)
        
        total_portfolio_value = self.get_total_portfolio_value()
        
        for symbol in self.allocatedStocks.keys():
            if symbol in self.stocks:
                info = self.get_stock_info(symbol)
                
                print(f"{symbol:<10} {info['quantity']:<12.3f} {self.format_currency(info['current_value']):<15} "
                      f"{info['current_value']/total_portfolio_value*100:>8.2f}%")
            else:
                print(f"{symbol:<10} {'0.000':<12} {self.format_currency(0):<15} {'0.00%':>10}")
        
        print("-" * 60)
        print(f"{'TOTAL':<10} {'':<12} {self.format_currency(total_portfolio_value):<15} {'100.00%':>10}")
    
    