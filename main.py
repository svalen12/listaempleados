#Creando variables y ciclos en python
menuOpciones=0

#pasos para crear una lista
#1. se crea una variable utilizando corchetes
listaProductos=[]

while menuOpciones != 3:
    print("Bienvenido a Empresa satrack")
    print("**********************************")

    print("1. Digita 1 para registrar el aprendiz: ")
    print("2. Digita 2 para ver la lista de aprendices ")
    print("3. Digita 3 para salir: ")

    menuOpciones=int(input("\nDigita una opcion: "))

if menuOpciones ==1 :
        print("🛒comenzaremos a registrar el aprendiz: \n")

        #un producto es un diccionario(objeto)
        #pasos para crear un diccionario
        #1creamos una variable utilizando llaves
        diccionarioProducto={}
        #2. Agrgamos valores y llaves al diccionario
        diccionarioProducto["id"]=int(input("Digita el id del aprendiz: "))
        diccionarioProducto["nombre"]=input("Digita el nombre del aprendiz: ")
        diccionarioProducto["edad"]=int(input("Digita la edad del aprendiz: "))
        diccionarioProducto["telefono"]=int(input("Digita el telefono del aprendiz: "))
      

        #3. Agregamos el diccionario a la lista
        listaProductos.append(diccionarioProducto)
        print("✔️aprendiz registrado correctamente... \n")
elif menuOpciones ==2:
        print("👀Revisaremos nuestra Lista: \n")
elif menuOpciones ==3:
        print("⌛Estamos calculando: \n")
else:
        print("✖️Aun no hemos implementado esa opcion... \n")