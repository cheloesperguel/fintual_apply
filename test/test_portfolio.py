"""
Pruebas unitarias para clase Portfolio.
"""

import unittest
from portfolio import Portfolio
from stock import Stock


class TestPortfolio(unittest.TestCase):
    """Pruebas básicas y fundamentales del sistema de rebalanceo"""
    
    def setUp(self):
        """Configurar un portfolio básico para las pruebas"""
        self.portfolio = Portfolio()
        
        self.stock_a = Stock("AAPL", 45000)  
        self.stock_b = Stock("GOOGL", 85000)   
        self.stock_c = Stock("MSFT", 65000)  
        
    def test_validate_correct_allocations(self):
        """Test: Las asignaciones deben sumar 100%"""
        self.portfolio.allocate_stock(self.stock_a, 50.0)
        self.portfolio.allocate_stock(self.stock_b, 30.0)
        self.portfolio.allocate_stock(self.stock_c, 20.0)
        
        self.assertTrue(self.portfolio.validate_allocations())
        
    def test_validate_incorrect_allocations(self):
        """Test: Error cuando las asignaciones no suman 100%"""
        self.portfolio.allocate_stock(self.stock_a, 50.0)
        self.portfolio.allocate_stock(self.stock_b, 30.0) 
        
        self.assertFalse(self.portfolio.validate_allocations())
        
    def test_rebalance(self):
        """Test: Ejecutar rebalanceo cuando es necesario"""
        self.portfolio.buy_stock_quantity(self.stock_a, 1.0)
        
        self.portfolio.allocate_stock(self.stock_a, 50.0)
        self.portfolio.allocate_stock(self.stock_b, 50.0)
        
        stocks_before = len(self.portfolio.stocks)
        
        self.portfolio.rebalance()
        
        stocks_after = len(self.portfolio.stocks)
        
        self.assertNotEqual(stocks_before, stocks_after)
        self.assertEqual(stocks_after, 2)
        self.assertIn(self.stock_b.symbol, self.portfolio.stocks)
        
        
        
    def test_perfectly_balanced_portfolio(self):
        """Test: Ejecutar rebalanceo en portfolio que ya está correctamente balanceado"""
        self.stock_a.updatePrice(40000)
        self.stock_b.updatePrice(40000)
        
        self.portfolio.buy_stock_quantity(self.stock_a, 1.0)
        self.portfolio.buy_stock_quantity(self.stock_b, 1.0)
        
        self.portfolio.allocate_stock(self.stock_a, 50.0)
        self.portfolio.allocate_stock(self.stock_b, 50.0)
        
        actions = self.portfolio.rebalance()
        
        self.assertEqual(len(actions), 0)
        self.assertIn(self.stock_a.symbol, self.portfolio.stocks)
        self.assertIn(self.stock_b.symbol, self.portfolio.stocks)
        self.assertEqual(self.portfolio.stocks[self.stock_a.symbol]['quantity'], 1)
        self.assertEqual(self.portfolio.stocks[self.stock_b.symbol]['quantity'], 1)


        
    def test_change_weights(self):
        """ Cambiar los pesos de stocks existentes dado que el precio ha cambiado"""
        self.stock_a.updatePrice(55000)
        self.stock_b.updatePrice(55000)
        
        self.portfolio.buy_stock_quantity(self.stock_a, 1.0)
        self.portfolio.buy_stock_quantity(self.stock_b, 1.0)
        
        self.portfolio.allocate_stock(self.stock_a, 70.0)
        self.portfolio.allocate_stock(self.stock_b, 30.0)
        
        actions = self.portfolio.rebalance()
        
        self.assertGreater(len(actions), 0) # hubieron movimientos
        
    def test_remove_stock(self):
        """Eliminar un stock de la estrategia, actualiza las posiciones sin tocar los stocks sin asignación"""
        self.portfolio.buy_stock_quantity(self.stock_a, 1.0)
        self.portfolio.buy_stock_quantity(self.stock_b, 1.0)
        self.portfolio.buy_stock_quantity(self.stock_c, 1.0)
            
        self.portfolio.allocate_stock(self.stock_a, 60.0)
        self.portfolio.allocate_stock(self.stock_b, 40.0)
        
        actions = self.portfolio.rebalance()
        
        self.assertGreater(len(actions), 0)
        self.assertIn(self.stock_c.symbol, self.portfolio.stocks)
        self.assertEqual(self.portfolio.stocks[self.stock_c.symbol]['quantity'], 1.0)
        self.assertIn(self.stock_a.symbol, self.portfolio.stocks)
        self.assertIn(self.stock_b.symbol, self.portfolio.stocks)
        

