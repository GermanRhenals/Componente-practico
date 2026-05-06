# German Rhenals
# PROGRAMACION
# FASE 4 COMPONENTE PRACTICO

from abc import ABC, abstractmethod
import datetime

# ================= LOGS =================
LOG_FILE = "logs_fj.txt"

# Funcion para guardar eventos en archivo
def log(mensaje):
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{datetime.datetime.now()}] {mensaje}\n")


# ================= EXCEPCIONES =================
class ErrorReserva(Exception):
    pass


# ================= CLASE ABSTRACTA =================
class Entidad(ABC):

    @abstractmethod
    def descripcion(self):
        pass


# ================= CLIENTE =================
class Cliente(Entidad):

    def __init__(self, idc, nombre, correo):
        # Validacion basica del nombre
        if not nombre or len(nombre) < 3:
            raise ValueError("Nombre inválido")

        self.idc = idc
        self.nombre = nombre
        self.correo = correo

    # Metodo para mostrar informacion del cliente
    def descripcion(self):
        return f"{self.idc} - {self.nombre} - {self.correo}"


# ================= SERVICIO =================
class Servicio(ABC):

    def __init__(self, nombre, costo):
        self.nombre = nombre
        self.costo = costo

    @abstractmethod
    def calcular(self, horas, descuento, impuesto):
        pass


# Servicio tipo sala
class Sala(Servicio):

    def calcular(self, horas, descuento, impuesto):
        base = self.costo * horas
        total = base - (base * descuento)
        total = total + (total * impuesto)
        return total


# Servicio tipo equipo
class Equipo(Servicio):

    def calcular(self, horas, descuento, impuesto):
        base = self.costo * horas
        total = base - (base * descuento)
        total = total + (total * impuesto)
        return total


# Servicio tipo asesoria
class Asesoria(Servicio):

    def calcular(self, horas, descuento, impuesto):
        base = self.costo * horas
        total = base - (base * descuento)
        total = total + (total * impuesto)
        return total


# ================= RESERVA =================
class Reserva:

    def __init__(self, cliente, servicio, horas):

        if cliente is None:
            raise ErrorReserva("Cliente no válido")

        if horas <= 0:
            raise ErrorReserva("Horas inválidas")

        self.cliente = cliente
        self.servicio = servicio
        self.horas = horas
        self.estado = "Pendiente"

    # Calcula el costo de la reserva
    def procesar(self, descuento=0, impuesto=0):
        try:
            costo = self.servicio.calcular(self.horas, descuento, impuesto)
            log("Reserva procesada correctamente")
            return costo

        except Exception as e:
            log(f"Error en reserva: {e}")
            raise

        finally:
            log("Proceso ejecutado")

    # Cambia estado a confirmada
    def confirmar(self):
        self.estado = "Confirmada"

    # Cambia estado a cancelada
    def cancelar(self):
        self.estado = "Cancelada"


# ================= SISTEMA =================
class SistemaFJ:

    def __init__(self):
        self.clientes = []
        self.reservas = []

    def agregar_cliente(self, cliente):
        self.clientes.append(cliente)

    def crear_reserva(self, cliente, servicio, horas):
        reserva = Reserva(cliente, servicio, horas)
        self.reservas.append(reserva)
        return reserva


# ================= PROGRAMA PRINCIPAL =================

sistema = SistemaFJ()

while True:

    print("\n--- MENU ---")
    print("1. Crear cliente")
    print("2. Crear reserva")
    print("3. Ver reservas")
    print("4. Salir")

    op = input("Opcion: ")

    try:

        # -------- CREAR CLIENTE --------
        if op == "1":

            if len(sistema.clientes) >= 10:
                print("Limite de clientes alcanzado")
                continue

            nombre = input("Nombre: ")
            cedula = input("Cedula: ")
            correo = input("Correo: ")

            c = Cliente(cedula, nombre, correo)
            sistema.agregar_cliente(c)

            print("Cliente creado correctamente")

        # -------- CREAR RESERVA --------
        elif op == "2":

            if not sistema.clientes:
                print("No hay clientes registrados")
                continue

            print("\nClientes:")
            for i, c in enumerate(sistema.clientes):
                print(i, c.descripcion())

            idx = int(input("Seleccione cliente: "))

            if idx < 0 or idx >= len(sistema.clientes):
                print("Cliente no valido")
                continue

            cliente = sistema.clientes[idx]

            print("\nServicios:")
            print("1. Sala")
            print("2. Equipo")
            print("3. Asesoria")

            s = input("Seleccione servicio: ")
            horas = int(input("Horas: "))

            # Crear servicio segun opcion
            if s == "1":
                servicio = Sala("Sala", 100)
            elif s == "2":
                servicio = Equipo("Equipo", 80)
            elif s == "3":
                servicio = Asesoria("Asesoria", 120)
            else:
                print("Servicio no valido")
                continue

            reserva = sistema.crear_reserva(cliente, servicio, horas)

            costo = reserva.procesar(descuento=0.1, impuesto=0.19)

            print("Costo:", costo)

            confirmar = input("¿Confirmar reserva? (s/n): ")

            if confirmar.lower() == "s":
                reserva.confirmar()
                print("Reserva confirmada")
            else:
                reserva.cancelar()
                print("Reserva cancelada")

        # -------- VER RESERVAS --------
        elif op == "3":

            if not sistema.reservas:
                print("No hay reservas")
                continue

            for r in sistema.reservas:
                print(r.cliente.descripcion(), "-", r.estado)

        # -------- SALIR --------
        elif op == "4":
            print("Saliendo del sistema")
            break

        else:
            print("Opcion invalida")

    except Exception as e:
        print("Error:", e)