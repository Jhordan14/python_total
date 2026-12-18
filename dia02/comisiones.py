"""
Calculador de comisiones.

Calcula la comisión del 13% de las ventas de cada trabajador,
se le hace 2 preguntas, su nombre y cuánto vendió en el mes,
el resultado no debe de tener más de 2 decimales para ser fácil de leer.
"""

nombre = input("Escribe tu nombre : ")
ventas_mes = input("¿Cuánto has vendido este mes? : ")
ventas_total = float(ventas_mes)
comision = round(ventas_total * 13 / 100, 2) # Redondea a 2 decimales por que necesitamos el valor de las comisiones y no que el modulo .2f agregue dos 0 si no hay decimales

print(f"Hola {nombre}, el total de tus comisiones es de : {comision:.2f}")