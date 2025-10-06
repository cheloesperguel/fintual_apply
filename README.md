# Sistema de Portfolio - Fintual Problem
# Autor: Marcelo Esperguel

## Descripción

Este proyecto es un representación reducida de un portafolio de inversiones con funcionalidad de rebalanceo. Desarrollado como solución al desafío técnico de Fintual.

## Estructura del Proyecto

```
├── main.py           # Archivo principal con ejemplos actualizados
├── portfolio.py      # Clase Portfolio con lógica de compra, venta y rebalanceo de stocks
├── stock.py          # Clase Stock para representar acciones
├── config.py         # Archivo de configuración
└── test/             # Pruebas unitarias
    ├── test_portfolio.py  # Pruebas unitarias para Portfolio
```


## Funcionalidades Principales

### Portfolio
- Gestión de stocks (agregar/actualizar/comprar/vender)
- Gestión de estrategia de inversión (asignaciones objetivo)
- Rebalanceo basado en la estrategia y con tolerancia configurable en archivo config.py


## Caso de uso 

El archivo `main.py` contiene ejemplos de uso del sistema de portfolio. A continuación se describen los pasos principales:

1. **Crear un Portfolio**: Se instancia un objeto de la clase `Portfolio`.
2. **Agregar Stocks**: Se utilizan métodos para agregar acciones al portfolio con sus respectivas asignaciones.
3. **Ejecutar Rebalanceo**: Se llama al método de rebalanceo para ajustar las asignaciones según la estrategia definida.
4. **Visualizar Resultados**: Se muestran los resultados del rebalanceo y el estado final del portfolio.

### Ejecutar Ejemplo de Rebalanceo

```bash
python main.py
```

## Pruebas Unitarias

### Ejecutar Pruebas Unitarias

Se crearon pruebas unitarias en el directorio `test/` para validar las funcionalidades del sistema de portfolio durante el desarrollo y asegurar su correcto funcionamiento.

```bash
# Pruebas básicas
python -m pytest test/ -v
```

### Cobertura de Pruebas


#### Validación de Asignaciones
- `test_validate_correct_allocations`: Verifica asignaciones que suman 100%
- `test_validate_incorrect_allocations`: Maneja error cuando asignaciones son inválidas

#### Rebalanceo
- `test_rebalance`: Ejecuta rebalanceo y verifica cambios en el portfolio
- `test_perfectly_balanced_portfolio`: Portfolio ya balanceado

#### Escenarios de Negocio
- `test_change_weights`: Cambiar pesos de stocks existentes
- `test_remove_stock`: Stock no asignado en estrategia se mantiene sin cambios


## Notas

- Los comentarios con ''' ''' se utilizan para documentar el código y explicar la lógica detrás de ciertas implementaciones.
- Los comentarios con  # son notas rápidas definidas por mi (Marcelo) para explicar decisiones puntuales en el código.
- Todos los comentarios fueron escritos en español para facilitar la lectura sin embargo el código está en inglés.
