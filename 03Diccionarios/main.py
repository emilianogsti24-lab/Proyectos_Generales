#DICCIONARIO
#crear y mostar
a={}
print(a)    
a={"nombre":"einstein","edad":30,"domicilio":"Calle Falsa 123","telefono":["555-1234","555-5678"]}
b={"nombre":"newton","edad":25,"domicilio":"Avenida Siempre Viva 742","telefono":"555-5678"}
print(a)
print(a["nombre"]) #mostrar un elemento del diccionario
a["edad"] = 31 #modificar un elemento
print(a)
#borrar un elemento de el diccionario
del a["edad"]
print(a)
a.pop("nombre") #otra forma de borrar un elemento
print("borra nombre",a)
#agregar un elemento al diccionario
a["titulo"]="Ingeniero"
print(a)

a.keys() #entrega las claves
a.values() #entrega los valores
a.items() #entrega tuplas con clave y valor

for clave in a.keys():
    print("clave:",clave)

for clave,valor in a.items():
    print(clave,"-",valor)

print("TRABAJO CON DICCIONARIOS DENTRO DE LISTAS")
#Agrega un diccionaerio mas a la lista 
c={"nombre":"Pedro","edad":40,"domicilio":"Calle Falsa 123","telefono":"555-1234"}
print("Pedro:",c)
#agregar un elemento a newton
b["titulo"]="Fisico"
print("Newton:",b)
#borrar el ultimo elemento del arreglo
b.popitem()
print("newton:",b)
#modificar la edad de einsten
a["edad"]=32
print("Einstein:",a)
#mostrar el segundo telefono de eistein
print("telefono Einstein:",a["telefono"][1])

