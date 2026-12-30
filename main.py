numeros = [1,5,50,3,14,2]
numeros.sort()
#numeros.filter(lambda x: x % 2 == 0)
#definicion de un diccionario con dos registro
persona = [{"nombre":"juan", "edad": 30, "ciudad": "Madrid"}
           ,{"nombre":"Ivan", "edad": 35, "ciudad": "Lima"}
           ]

print ("datos de diccionario personal")

for x  in persona:
    print (x["nombre"])

#for i  in numeros:
 #   print (i)
    
    
#uso de merga en python
frutas = ["uva", "pera", "manzana"]
print ("imprimiar lista de frutas")
frutas.append("sandia")
print(frutas)
