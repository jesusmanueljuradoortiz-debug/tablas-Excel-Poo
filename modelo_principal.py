from modelo_usuario import Usuario
from modelo_numero import Numero
from modelo_calculadora import Calculadora



object_num1 = Numero(8)
object_num2 = Numero(10)
objeto_usuario = Usuario("Jesus", "1524")

object_calculadora = Calculadora("25/05/1991", "suma")

resultado = object_calculadora.hacer_operacion(object_num1, object_num2, "suma")
object_calculadora.guardar_(objeto_usuario)

print("Resultado de la operación:", resultado)
object_calculadora.imprimir_calculadora()
print("Información del usuario:")
objeto_usuario.mostrar_informacion()