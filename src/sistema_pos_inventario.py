"""
Sistema POS y Control de Inventario - MiPyME: Cafetería y Panadería Artesanal "Grano & Aroma"
Proyecto2026 - Equipo NovaTech
Integrantes:
- Fabian Olivares Piña (202410834) - Product Owner
- Karla Daniela Estudillo Lopez (202410912) - Scrum Master
- Francisco Emmanuel Estrada Juarez (202411045) - Developer
- Berenice Sanchez Jimenez (202411189) - Developer
"""

from datetime import datetime


class SistemaPOS:
    def __init__(self):
        # Catálogo inicial de productos (HU-01)
        self.inventario = {
            "P01": {"nombre": "Café Americano 12oz", "categoria": "Café", "precio": 45.0, "stock": 25},
            "P02": {"nombre": "Capuchino Vainilla", "categoria": "Café", "precio": 60.0, "stock": 18},
            "P03": {"nombre": "Rol de Canela Artesanal", "categoria": "Panadería", "precio": 42.0, "stock": 4},
            "P04": {"nombre": "Croissant de Mantequilla", "categoria": "Panadería", "precio": 38.0, "stock": 12},
            "P05": {"nombre": "Cold Brew Naranja", "categoria": "Bebidas Frías", "precio": 65.0, "stock": 3},
        }
        self.ventas = []

    def mostrar_catalogo(self):
        """HU-02: Consulta de disponibilidad en tiempo real."""
        print("\n--- CATÁLOGO DE PRODUCTOS (GRANO & AROMA) ---")
        print(f"{'ID':<6} {'Producto':<28} {'Categoría':<16} {'Precio':<10} {'Stock'}")
        print("-" * 72)
        for pid, datos in self.inventario.items():
            alerta = " [STOCK BAJO]" if datos["stock"] <= 5 else ""
            print(f"{pid:<6} {datos['nombre']:<28} {datos['categoria']:<16} ${datos['precio']:<9.2f} {datos['stock']}{alerta}")

    def agregar_producto(self, pid, nombre, categoria, precio, stock):
        """HU-01: Registro de nuevos productos en el catálogo."""
        if pid in self.inventario:
            print(f"Error: El ID '{pid}' ya existe en el catálogo.")
            return
        self.inventario[pid] = {
            "nombre": nombre,
            "categoria": categoria,
            "precio": float(precio),
            "stock": int(stock)
        }
        print(f"Producto '{nombre}' registrado correctamente.")

    def registrar_venta(self, pid, cantidad, descuento_pct=0):
        """HU-03, HU-04, HU-09, HU-10: Registro de venta, validación de stock y ticket."""
        if pid not in self.inventario:
            print("Error: Producto no encontrado.")
            return

        producto = self.inventario[pid]
        if cantidad <= 0 or cantidad > producto["stock"]:
            print(f"Stock insuficiente para '{producto['nombre']}'. Disponible: {producto['stock']} unidades.")
            return

        subtotal = producto["precio"] * cantidad
        descuento = subtotal * (descuento_pct / 100.0)
        total = subtotal - descuento
        producto["stock"] -= cantidad

        registro = {
            "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "producto": producto["nombre"],
            "cantidad": cantidad,
            "subtotal": subtotal,
            "descuento": descuento,
            "total": total
        }
        self.ventas.append(registro)

        print("\n========== TICKET DE VENTA ==========")
        print(f"Fecha:     {registro['fecha']}")
        print(f"Producto:  {registro['producto']} (x{cantidad})")
        print(f"Subtotal:  ${subtotal:.2f}")
        print(f"Descuento: -${descuento:.2f} ({descuento_pct}%)")
        print(f"TOTAL:     ${total:.2f}")
        print("=====================================")

    def alertas_stock_minimo(self, umbral=5):
        """HU-05: Alerta de stock mínimo."""
        print(f"\n--- ALERTAS DE STOCK MÍNIMO (<= {umbral} unidades) ---")
        bajos = [f"- {d['nombre']} (ID: {pid}): {d['stock']} uds." for pid, d in self.inventario.items() if d["stock"] <= umbral]
        if bajos:
            for b in bajos:
                print(b)
        else:
            print("Todos los productos cuentan con stock suficiente.")

    def corte_caja_diario(self):
        """HU-07: Resumen de corte de caja."""
        print("\n--- CORTE DE CAJA DIARIO ---")
        total_recaudado = sum(v["total"] for v in self.ventas)
        print(f"Ventas realizadas: {len(self.ventas)}")
        print(f"Total recaudado:   ${total_recaudado:.2f}")


def menu():
    pos = SistemaPOS()
    while True:
        print("\n=== SISTEMA POS - CAFETERÍA GRANO & AROMA ===")
        print("1. Ver catálogo e inventario")
        print("2. Registrar nuevo producto")
        print("3. Registrar venta")
        print("4. Ver alertas de stock mínimo")
        print("5. Generar corte de caja")
        print("6. Salir")
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            pos.mostrar_catalogo()
        elif opcion == "2":
            pid = input("ID del producto (ej. P06): ").strip().upper()
            nombre = input("Nombre del producto: ").strip()
            cat = input("Categoría: ").strip()
            precio = float(input("Precio: "))
            stock = int(input("Stock inicial: "))
            pos.agregar_producto(pid, nombre, cat, precio, stock)
        elif opcion == "3":
            pos.mostrar_catalogo()
            pid = input("ID del producto a vender: ").strip().upper()
            cant = int(input("Cantidad: "))
            desc = float(input("Porcentaje de descuento (0 si no aplica): "))
            pos.registrar_venta(pid, cant, desc)
        elif opcion == "4":
            pos.alertas_stock_minimo()
        elif opcion == "5":
            pos.corte_caja_diario()
        elif opcion == "6":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción inválida.")


if __name__ == "__main__":
    menu()
