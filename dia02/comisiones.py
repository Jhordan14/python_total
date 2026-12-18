"""
Calculador de comisiones.

Calcula la comisión del 13% de las ventas de cada trabajador,
se le hace 2 preguntas, su nombre y cuánto vendió en el mes,
el resultado no debe de tener más de 2 decimales para ser fácil de leer.
"""

nombre = input("Escribe tu nombre : ")
ventas_mes = input("¿Cuanto has vendido este mes? : ")
ventas_total = float(ventas_mes)
comision = round(ventas_total * 13 / 100)

print(f"Hola {nombre}, el total de tus comisiones es de : {comision: .2f}")