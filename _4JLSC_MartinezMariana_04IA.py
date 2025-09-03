import math

class FiguraGeometrica:
    def descripcion(self):
        return "Soy una figura geométrica"

    def area(self):
        return 0

class Cuadrilatero(FiguraGeometrica):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def descripcion(self):
        return "Cuadrilátero"

    def area(self):
        return self.base * self.altura

class Triangulo(FiguraGeometrica):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def descripcion(self):
        return "Triángulo"

    def area(self):
        return (self.base * self.altura) / 2

class Circulo(FiguraGeometrica):
    def __init__(self, radio):
        self.radio = radio

    def descripcion(self):
        return "Círculo"

    def area(self):
        return math.pi * (self.radio ** 2)

def seleccionar_unidad():
    print("\nSelecciona la unidad de medida:")
    print("1. Centímetros")
    print("2. Metros")
    print("3. Pulgadas")
    unidades = {1: "cm", 2: "m", 3: "in"}

    while True:
        try:
            opcion = int(input("Opción: "))
            if opcion in unidades:
                return unidades[opcion]
            else:
                print("⚠️ Opción inválida. Intenta de nuevo.")
        except ValueError:
            print("⚠️ Ingresa un número válido.")

def main():
    while True:
        print("\n=== Menú de Figuras Geométricas ===")
        print("1. Cuadrilátero")
        print("2. Triángulo")
        print("3. Círculo")
        print("0. Salir")

        try:
            opcion = int(input("Selecciona una opción: "))
        except ValueError:
            print("⚠️ Error: ingresa un número válido.")
            continue

        if opcion == 0:
            print("👋 Gracias por usar el programa, . ¡Hasta luego!")
            break

        unidad = seleccionar_unidad()
        figura = None

        try:
            if opcion == 1:
                base = float(input(f"Ingrese la base ({unidad}): "))
                altura = float(input(f"Ingrese la altura ({unidad}): "))
                figura = Cuadrilatero(base, altura)

            elif opcion == 2:
                base = float(input(f"Ingrese la base ({unidad}): "))
                altura = float(input(f"Ingrese la altura ({unidad}): "))
                figura = Triangulo(base, altura)

            elif opcion == 3:
                radio = float(input(f"Ingrese el radio ({unidad}): "))
                figura = Circulo(radio)

            else:
                print("⚠️ Opción no válida. Intenta de nuevo.")
                continue

            print(f"\n🧾 {figura.descripcion()}")
            print(f"📐 Área: {figura.area():.2f} {unidad}²")

        except ValueError:
            print("⚠️ Error: ingresa valores numéricos válidos.")
            continue

if __name__ == "__main__":
    main()

