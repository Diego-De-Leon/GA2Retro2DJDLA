# Retroalimentacion GA2 - DJDLA
# Analisis de Sistemas - DJDLA
# Diego Jose De Leon Alvarado
# Ejercicio7 - DJDLA

# Solicitamos el precio - DJDLA
precio = input("Introduce el precio del producto con dos decimales:  ")
# Impresion - DJDLA
print(precio[:precio.find('.')], "quetzales y ", precio[precio.find('.')+1:], "centimos.")