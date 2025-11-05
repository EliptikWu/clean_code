"""
Sistema de Gestión de Empleados
Implementa principios Clean Code: DRY, KISS y YAGNI
"""


class Empleado:
    """
    Clase que representa a un empleado con sus datos básicos.
    
    Principio KISS: Clase simple con responsabilidades claras.
    Principio YAGNI: Solo atributos y métodos necesarios.
    """
    
    def __init__(self, nombre: str, edad: int, salario_base: float):
        """
        Inicializa un nuevo empleado.
        
        Args:
            nombre: Nombre completo del empleado
            edad: Edad del empleado en años
            salario_base: Salario base mensual
        """
        self.nombre = nombre
        self.edad = edad
        self.salario_base = salario_base
    
    def calcular_salario_mensual(self, bonificacion: float = 0, deduccion: float = 0) -> float:
        """
        Calcula el salario mensual incluyendo bonificaciones y deducciones.
        
        Args:
            bonificacion: Monto adicional a sumar (default: 0)
            deduccion: Monto a restar (default: 0)
            
        Returns:
            Salario mensual total
            
        Principio KISS: Cálculo simple y directo
        """
        return self.salario_base + bonificacion - deduccion
    
    def mostrar_informacion(self) -> None:
        """
        Muestra la información completa del empleado.
        
        Principio DRY: Centraliza el formato de visualización
        """
        salario = self.calcular_salario_mensual()
        print(f"\n{'='*50}")
        print(f"Nombre: {self.nombre}")
        print(f"Edad: {self.edad} años")
        print(f"Salario Mensual: ${salario:,.2f}")
        print(f"{'='*50}")
    
    def __str__(self) -> str:
        """Representación en string del empleado."""
        return f"{self.nombre} - {self.edad} años - ${self.salario_base:,.2f}"


class AdministradorEmpleados:
    """
    Clase que administra una lista de empleados.
    
    Principio Single Responsibility: Solo se encarga de administrar empleados.
    Principio KISS: Estructura simple con lista de empleados.
    """
    
    def __init__(self):
        """Inicializa el administrador con una lista vacía de empleados."""
        self._empleados = []
    
    def agregar_empleado(self, empleado: Empleado) -> None:
        """
        Agrega un nuevo empleado al sistema.
        
        Args:
            empleado: Instancia de la clase Empleado
        """
        self._empleados.append(empleado)
        print(f"✓ Empleado '{empleado.nombre}' agregado exitosamente.")
    
    def calcular_salarios_todos(self) -> None:
        """
        Calcula y muestra el salario mensual de todos los empleados.
        
        Principio DRY: Reutiliza el método calcular_salario_mensual de cada empleado
        """
        if not self._empleados:
            print("No hay empleados registrados.")
            return
        
        print(f"\n{'='*50}")
        print("CÁLCULO DE SALARIOS MENSUALES")
        print(f"{'='*50}")
        
        total_salarios = 0
        for empleado in self._empleados:
            salario = empleado.calcular_salario_mensual()
            total_salarios += salario
            print(f"{empleado.nombre:.<30} ${salario:>12,.2f}")
        
        print(f"{'-'*50}")
        print(f"{'TOTAL':.<30} ${total_salarios:>12,.2f}")
        print(f"{'='*50}\n")
    
    def mostrar_todos_empleados(self) -> None:
        """
        Muestra la información detallada de todos los empleados.
        
        Principio DRY: Reutiliza el método mostrar_informacion de cada empleado
        """
        if not self._empleados:
            print("No hay empleados registrados.")
            return
        
        print(f"\n{'#'*50}")
        print(f"LISTADO COMPLETO DE EMPLEADOS ({len(self._empleados)} total)")
        print(f"{'#'*50}")
        
        for i, empleado in enumerate(self._empleados, 1):
            print(f"\n[Empleado #{i}]")
            empleado.mostrar_informacion()
    
    def obtener_cantidad_empleados(self) -> int:
        """Retorna la cantidad de empleados registrados."""
        return len(self._empleados)


def limpiar_pantalla():
    """
    Simula limpieza de pantalla con saltos de línea.
    Principio KISS: Simple y efectivo.
    """
    print("\n" * 2)


def solicitar_numero(mensaje: str, tipo=float) -> float:
    """
    Solicita un número al usuario con validación.
    
    Args:
        mensaje: Mensaje a mostrar al usuario
        tipo: Tipo de dato a solicitar (float o int)
    
    Returns:
        Número ingresado válido
        
    Principio DRY: Centraliza la validación de números
    """
    while True:
        try:
            valor = tipo(input(mensaje))
            if valor < 0:
                print("Error: El valor no puede ser negativo.")
                continue
            return valor
        except ValueError:
            print("Error: Por favor ingresa un número válido.")


def agregar_empleado_interactivo(admin: AdministradorEmpleados) -> None:
    """
    Agrega un empleado solicitando datos por input.
    
    Principio DRY: Función reutilizable para agregar empleados
    """
    print("\n" + "="*50)
    print("AGREGAR NUEVO EMPLEADO")
    print("="*50)
    
    nombre = input("Nombre completo: ").strip()
    if not nombre:
        print("El nombre no puede estar vacío.")
        return
    
    edad = solicitar_numero("Edad: ", int)
    salario = solicitar_numero("Salario base mensual: $", float)
    
    empleado = Empleado(nombre, edad, salario)
    admin.agregar_empleado(empleado)


def calcular_salario_individual(admin: AdministradorEmpleados) -> None:
    """
    Calcula salario de un empleado específico con bonificaciones/deducciones.
    
    Principio KISS: Proceso simple y directo
    """
    if admin.obtener_cantidad_empleados() == 0:
        print("\nNo hay empleados registrados.")
        return
    
    print("\n" + "="*50)
    print("CALCULAR SALARIO INDIVIDUAL")
    print("="*50)
    
    # Mostrar lista de empleados
    print("\nEmpleados registrados:")
    for i, empleado in enumerate(admin._empleados, 1):
        print(f"{i}. {empleado.nombre}")
    
    # Seleccionar empleado
    num = solicitar_numero(f"\nSelecciona empleado (1-{admin.obtener_cantidad_empleados()}): ", int)
    
    if num < 1 or num > admin.obtener_cantidad_empleados():
        print("Número de empleado inválido.")
        return
    
    empleado = admin._empleados[int(num) - 1]
    
    print(f"\nEmpleado: {empleado.nombre}")
    print(f"Salario base: ${empleado.salario_base:,.2f}")
    
    # Solicitar bonificación y deducción
    bonificacion = solicitar_numero("\nBonificación (0 si no aplica): $", float)
    deduccion = solicitar_numero("Deducción (0 si no aplica): $", float)
    
    salario_final = empleado.calcular_salario_mensual(bonificacion, deduccion)
    
    print("\n" + "-"*50)
    print(f"+ Bonificación: ${bonificacion:,.2f}")
    print(f"- Deducción: ${deduccion:,.2f}")
    print(f"{'='*50}")
    print(f"SALARIO FINAL: ${salario_final:,.2f}")
    print("="*50)


def mostrar_menu() -> None:
    """
    Muestra el menú principal del sistema.
    
    Principio DRY: Menú centralizado
    """
    print("\n" + "="*50)
    print("SISTEMA DE GESTIÓN DE EMPLEADOS")
    print("="*50)
    print("1. Agregar nuevo empleado")
    print("2. Mostrar todos los empleados")
    print("3. Calcular salarios de todos")
    print("4. Calcular salario individual (con bonificaciones)")
    print("5. Salir")
    print("="*50)


def main():
    """
    Función principal con menú interactivo.
    
    Principio KISS: Flujo simple y claro
    Principio YAGNI: Solo opciones necesarias
    """
    admin = AdministradorEmpleados()
    
    print("¡BIENVENIDO AL SISTEMA DE GESTIÓN DE EMPLEADOS!")
    
    while True:
        mostrar_menu()
        
        opcion = input("\nSelecciona una opción: ").strip()
        
        if opcion == "1":
            agregar_empleado_interactivo(admin)
            
        elif opcion == "2":
            limpiar_pantalla()
            admin.mostrar_todos_empleados()
            
        elif opcion == "3":
            limpiar_pantalla()
            admin.calcular_salarios_todos()
            
        elif opcion == "4":
            limpiar_pantalla()
            calcular_salario_individual(admin)
            
        elif opcion == "5":
            print("\n" + "="*50)
            print("¡Gracias por usar el sistema!")
            print(f"Total de empleados registrados: {admin.obtener_cantidad_empleados()}")
            print("="*50 + "\n")
            break
            
        else:
            print("\nOpción inválida. Por favor selecciona 1-5.")
        
        input("\nPresiona ENTER para continuar...")
        limpiar_pantalla()


if __name__ == "__main__":
    main()