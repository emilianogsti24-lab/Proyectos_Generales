print ("Hola mundo con Python")
#LISTAS
#Declaracion de la lista e imprimir
a=[]
print(a)
a=["hola","buenos días","saludos"]
print(a)
print(a[1])

#Modificar un elemento de la lista
a[0]="Hello"
print(a)
#Agregar un elemento a la lista
a.append("bon jour")
print(a)
a.insert(1,"hola")
print(a)
#Eliminar un elemento de la lista
a.pop()#elimina el ultimo elemento
print(a)
a.remove("buenos días")
print(a)
a.clear()#elimina todos los elementos
print(a)

#FUNCIONES 
a=["Buenos dias ","Nice day ","boungiorno ","boungiorno "]
print(a)
#contar un elemento de la lista
print(a.count("boungiorno "))
#contar todos los elementos de la lista
print(len(a))
#posicion de un elemento
print(a.index("Nice day "))
#ordenar datos numericos
a=[5,3,8,1,4]
a.sort()
print(a)

