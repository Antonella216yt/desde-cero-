# Se aplica if si quieres poner una condicion , 
# se utiliza varios elif cuando solo quieres de los 7 condicionales solo 1 se cumple y lo demas no
# se usa varios if  cuando solo quieres de los 7 condicionales 1 o mas que se cumple. Puede cumplirse 2 hasta 7 condicionales 
nota = int(input('Dime tu nota: '))


if nota >= 11:
    print("Aprobaste",nota)
else:
    print("Desaprobaste")
