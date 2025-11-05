"""
Tests Unitarios - Sistema de Gestión de Empleados
"""

import unittest
from sistema_empleados import Empleado, AdministradorEmpleados


class TestEmpleado(unittest.TestCase):
    """Tests para la clase Empleado."""
    
    def setUp(self):
        """Configuración inicial para cada test."""
        self.empleado = Empleado("Juan Pérez", 30, 5000000)
    
    def test_crear_empleado(self):
        """Test: Crear un empleado correctamente."""
        self.assertEqual(self.empleado.nombre, "Juan Pérez")
        self.assertEqual(self.empleado.edad, 30)
        self.assertEqual(self.empleado.salario_base, 5000000)
    
    def test_calcular_salario_sin_bonificaciones(self):
        """Test: Calcular salario base sin bonificaciones ni deducciones."""
        salario = self.empleado.calcular_salario_mensual()
        self.assertEqual(salario, 5000000)
    
    def test_calcular_salario_con_bonificacion(self):
        """Test: Calcular salario con bonificación."""
        salario = self.empleado.calcular_salario_mensual(bonificacion=1000000)
        self.assertEqual(salario, 6000000)
    
    def test_calcular_salario_con_deduccion(self):
        """Test: Calcular salario con deducción."""
        salario = self.empleado.calcular_salario_mensual(deduccion=500000)
        self.assertEqual(salario, 4500000)
    
    def test_calcular_salario_completo(self):
        """Test: Calcular salario con bonificación y deducción."""
        salario = self.empleado.calcular_salario_mensual(
            bonificacion=1500000,
            deduccion=800000
        )
        self.assertEqual(salario, 5700000)
    
    def test_str_representation(self):
        """Test: Representación en string del empleado."""
        resultado = str(self.empleado)
        self.assertIn("Juan Pérez", resultado)
        self.assertIn("30 años", resultado)


class TestAdministradorEmpleados(unittest.TestCase):
    """Tests para la clase AdministradorEmpleados."""
    
    def setUp(self):
        """Configuración inicial para cada test."""
        self.admin = AdministradorEmpleados()
        self.emp1 = Empleado("María García", 28, 3500000)
        self.emp2 = Empleado("Carlos López", 35, 4200000)
    
    def test_crear_administrador_vacio(self):
        """Test: Crear administrador sin empleados."""
        self.assertEqual(self.admin.obtener_cantidad_empleados(), 0)
    
    def test_agregar_un_empleado(self):
        """Test: Agregar un empleado al sistema."""
        self.admin.agregar_empleado(self.emp1)
        self.assertEqual(self.admin.obtener_cantidad_empleados(), 1)
    
    def test_agregar_multiples_empleados(self):
        """Test: Agregar varios empleados al sistema."""
        self.admin.agregar_empleado(self.emp1)
        self.admin.agregar_empleado(self.emp2)
        self.assertEqual(self.admin.obtener_cantidad_empleados(), 2)
    
    def test_lista_vacia_no_genera_error(self):
        """Test: Métodos funcionan con lista vacía sin errores."""
        try:
            self.admin.mostrar_todos_empleados()
            self.admin.calcular_salarios_todos()
            test_passed = True
        except Exception:
            test_passed = False
        
        self.assertTrue(test_passed)


class TestIntegracion(unittest.TestCase):
    """Tests de integración del sistema completo."""
    
    def test_flujo_completo(self):
        """Test: Flujo completo del sistema."""
        # Crear empleados
        emp1 = Empleado("Ana Martínez", 42, 5800000)
        emp2 = Empleado("Luis Rodríguez", 31, 3900000)
        
        # Crear administrador y agregar empleados
        admin = AdministradorEmpleados()
        admin.agregar_empleado(emp1)
        admin.agregar_empleado(emp2)
        
        # Verificar que se agregaron correctamente
        self.assertEqual(admin.obtener_cantidad_empleados(), 2)
        
        # Calcular salario de un empleado específico
        salario_ana = emp1.calcular_salario_mensual(bonificacion=500000)
        self.assertEqual(salario_ana, 6300000)
    
    def test_calculos_multiples_empleados(self):
        """Test: Cálculos con diferentes bonificaciones."""
        empleados = [
            Empleado("Empleado 1", 25, 3000000),
            Empleado("Empleado 2", 30, 4000000),
            Empleado("Empleado 3", 35, 5000000)
        ]
        
        admin = AdministradorEmpleados()
        
        for emp in empleados:
            admin.agregar_empleado(emp)
        
        self.assertEqual(admin.obtener_cantidad_empleados(), 3)


def run_tests():
    """Ejecutar todos los tests y mostrar resultados."""
    print("\n" + "="*60)
    print("EJECUTANDO TESTS UNITARIOS")
    print("="*60 + "\n")
    
    # Crear suite de tests
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Agregar todas las clases de test
    suite.addTests(loader.loadTestsFromTestCase(TestEmpleado))
    suite.addTests(loader.loadTestsFromTestCase(TestAdministradorEmpleados))
    suite.addTests(loader.loadTestsFromTestCase(TestIntegracion))
    
    # Ejecutar tests con verbosidad
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Resumen final
    print("\n" + "="*60)
    print("RESUMEN DE TESTS")
    print("="*60)
    print(f"Tests ejecutados: {result.testsRun}")
    print(f"Tests exitosos: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Tests fallidos: {len(result.failures)}")
    print(f"Errores: {len(result.errors)}")
    
    if result.wasSuccessful():
        print("\n✓ ¡TODOS LOS TESTS PASARON EXITOSAMENTE!")
    else:
        print("\n✗ Algunos tests fallaron.")
    
    print("="*60 + "\n")
    
    return result


if __name__ == "__main__":
    run_tests()