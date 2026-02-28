#Llamar la funcion
from funcionUno import crear_lista_estudiantes
from funcionDos import crear_lista_notas
from funcionTres import calcular_promedio_notas
from funcionCuatro import evaluar_bicicleta

#Paso 1 Creo el equipo invocar la funcion
equipoUno=crear_lista_estudiantes(4)

#paso 2 evaluar los componentes de eficiencia, estabilidad y parecido de la bicicleta
notasEficiencia=crear_lista_notas(50)
notasEstabilidad=crear_lista_notas(50)
notasParecido=crear_lista_notas(50)

#Paso 3 calcular la nota promedio de cada componente
eficiencia=calcular_promedio_notas(notasEficiencia)
estabilidad=calcular_promedio_notas(notasEstabilidad)
parecido=calcular_promedio_notas(notasParecido)

#Evaluo la bicicleta
evaluacionFinal=evaluar_bicicleta(eficiencia,estabilidad,parecido)

#muestro el resultado
print(f"el resultado del equipo 1 fue: {evaluacionFinal}")
