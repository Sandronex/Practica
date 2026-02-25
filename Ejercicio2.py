

espacio_libre_gb = 10

if espacio_libre_gb < 10:
 
 print("Alerta! El espacio libre en disco es crítico. Requiere limpieza urgente.")

elif espacio_libre_gb >= 10 and espacio_libre_gb <= 50:
 
 print("Advertencia: El espacio libre en disco es bajo. Considere realizar una revisión.")

else:
  print("El espacio libre en disco es adecuado")
  