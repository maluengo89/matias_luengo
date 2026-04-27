PRECIO_NUTRICION = 10000
PRECIO_ESTETICA = 5000
UMBRAL_DESC = 80000
PORC_DESC = 0.20

while True:
    paciente = input("¿Ingresar paciente? (s/n): ").strip().lower()
    if paciente != "s":
        break

    cantidad_nutricion = int(input("Cantidad de estudios de Nutrición: "))
    cantidad_estetica = int(input("Cantidad de estudios de Estética: "))

    total = cantidad_nutricion * PRECIO_NUTRICION + cantidad_estetica * PRECIO_ESTETICA

    if total > UMBRAL_DESC:
        descuento = total * PORC_DESC
    else:
        descuento = 0

    total_a_pagar = total - descuento

    print(f"Total sin descuento: {total:,} pesos")
    print(f"Descuento aplicado: {descuento:,} pesos")
    print(f"Total a pagar: {total_a_pagar:,} pesos")
    print("-" * 30)
