origen = []
destino = []
codigo_recorrido=[]
distancia_km = []
tipo_bus = []
servicio = []
tiene_wifi = []

precio = []
asientos = []
while True:
    opciones = int(input("""==========
 
MENÚ PRINCIPAL
 
==========

1. Asientos por ciudad de origen

2. Búsqueda de recorridos por rango de precio

3. Actualizar precio de recorrido

4. Agregar recorrido

5. Eliminar recorrido

6. Salir

====================================="""))
    
    if opciones == 1:
        def asientos_origen(variable):
            total_de_asientos = 0
            for x in range(len(origen)):
                if origen[x] == variable:
                    total_de_asientos += int(asientos[x])
            print("El total de asientos disponibles es: ", total_de_asientos )


        ciudad_de_origen =input("Ingrese ciudad de origen a consultar: ")
        if ciudad_de_origen.isalpha() == True:
            asientos_origen(ciudad_de_origen)

    elif opciones == 2:
        lista_de_opciones = []

        precio_min = int(input("Ingrese precio mínimo: "))
        precio_max = int(input("Ingrese precio máximo: "))

        for x in range(len(precio)):
            if precio[x]< precio_min or precio[x] > precio_max:
                precio.remove(precio[x])
                destino.remove(destino[x])
                codigo_recorrido.remove(codigo_recorrido[x])

        for x in range (len(precio)):
            lista_de_opciones.append(origen[x],'-',destino[x], '-', asientos[x])

        print("Los recorridos encontrados son: ", lista_de_opciones)


    elif opciones == 3: 
        variable_opcion_3= 0
        while variable_opcion_3 == 0:
            recorrido=input("Ingrese código del recorrido: ")
            nuevo_precio=input("Ingrese nuevo precio: ")
            try:
                codigo_recorrido.index(recorrido)

            except ValueError:
                print ("El código no existe")
            finally:
                decision=input("¿Desea actualizar otro precio (s/n)?: ")
                if decision == 'n':
                    variable_opcion_3 += 1


    elif opciones == 4:

        codigo=input("Ingrese código del recorrido: ")
        lugar_o=input("Ingrese origen: ")
        lugar_d=input("Ingrese destino: ")
        trayecto=input("Ingrese distancia (km): ")
        bus=input("Ingrese tipo de bus (normal/semi-cama/cama): ")
        diaon=input("Ingrese servicio (dia/noche): ")
        wifi=input("¿Tiene WiFi? (s/n): ")
        elprecio=input("Ingrese precio: ")
        losasientos=input("Ingrese asientos: ")

        codigo_recorrido.append(codigo)
        origen.append(lugar_o)
        destino.append(lugar_d)
        distancia_km.append(trayecto)
        tipo_bus.append(bus)
        servicio.append(diaon)
        tiene_wifi.append(wifi)
        precio.append(elprecio)
        asientos.append(losasientos)

        print("Recorrido agregado")

    elif opciones == 5:

        codigoaeliminar=input("Ingrese código del recorrido: ")

        try:
            codigo_recorrido.index(codigoaeliminar)

            if codigo_recorrido.index(codigoaeliminar) >= 0:
                codigo_recorrido.remove(codigo_recorrido.index(codigoaeliminar))
                origen.remove(codigo_recorrido.index(codigoaeliminar))
                destino.remove(codigo_recorrido.index(codigoaeliminar))
                distancia_km.remove(codigo_recorrido.index(codigoaeliminar))
                tipo_bus.remove(codigo_recorrido.index(codigoaeliminar))
                servicio.remove(codigo_recorrido.index(codigoaeliminar))
                tiene_wifi.remove(codigo_recorrido.index(codigoaeliminar))
                precio.remove(codigo_recorrido.index(codigoaeliminar))
                asientos.remove(codigo_recorrido.index(codigoaeliminar))

                print("Recorrido eliminado")
        except ValueError:
            print ("El código no existe")

    elif opciones == 6:
        print("Programa finalizado")
        break


        

            


