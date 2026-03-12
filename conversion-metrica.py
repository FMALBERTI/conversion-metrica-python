#Paso 1 : solicitar al usuario las medidas de las piezas del mueble en cms
medida_en_cms = float(input("por favor, ingresar las medidas de la pieza del mueble (en cms): " ))

#Paso 2: convertir las medidas de cm a pulgadas

medida_en_pulgadas = medida_en_cms / 2.54



#Paso 3: mostrar las medidas convertidas en pulgadas al usuario

print (" las medidas en pulgadas de la pieza ingresada son" , medida_en_pulgadas)