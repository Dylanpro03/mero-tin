costo = int(input("costo de la comida :"))

porcentaje = int(input("PORCENTAJE DE PROPINA :"))

personas = int(input("NUMERO DE PERSONAS que van a dividir la cuenta :"))

propina = (costo * porcentaje) / 100
costo_propina = costo + propina

costo_total2 = (costo / personas)

if propina > 0:
  print(f"el total de la cuenta es de {costo_total1} por persona en total")
else:
  print(f"el total de la cuenta es de {costo_total2} por persona en total")