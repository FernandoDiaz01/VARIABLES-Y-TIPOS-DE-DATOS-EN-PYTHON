
n1 = int(input("Ingrese el primer numero: "))
n2 = int(input("Ingrese el segundo numero: "))



menu="""
Elija la operacion
1)Sumar  2)Restar
3)Multiplicar 4) Dividir
5) Salir
""" 
print(menu)

opcion = input("Ingrese una opcion: ")
print(f"Elegiste la opcion {opcion}")

match opcion :
    case "1":
        print(n1 + n2)
    case "2":
        print(n1 - n2)
    case "3":
        print(n1 * n2)
    case "4":

        print(n1 / n2)        
