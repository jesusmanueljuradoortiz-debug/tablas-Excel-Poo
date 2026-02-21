class Calculadora:
    def __init__(self, fecha, tipo_operacion):
        self.fecha = fecha
        self.tipo_operacion = tipo_operacion
        self.resultado = None
        self.texto = ""

    def get_tipo_operacion(self):
        return self.tipo_operacion

    def get_resultado(self):
        return self.resultado

    def set_resultado(self, nuevo_resultado):
        self.resultado = nuevo_resultado

    def get_fecha(self):
        return self.fecha

    def set_fecha(self, nueva_fecha):
        self.fecha = nueva_fecha

    def realizar_operacion(self, num1, num2, operacion=None):
        op = operacion or self.tipo_operacion
        # accept Numero instances or raw numbers
        a = num1.numero if hasattr(num1, 'numero') else num1
        b = num2.numero if hasattr(num2, 'numero') else num2

        if op == "suma":
            self.resultado = a + b
        elif op == "resta":
            self.resultado = a - b
        elif op == "multiplicacion":
            self.resultado = a * b
        elif op in ("division", "divicion"):
            if b != 0:
                self.resultado = a / b
            else:
                self.resultado = "error: division por cero"
        else:
            self.resultado = "operacion no soportada"

        return self.resultado

    # compatibility methods from previous code
    def hacer_operacion(self, num1, num2, operacion=None):
        return self.realizar_operacion(num1, num2, operacion)

    def guardar(self, usuario):
        # simple placeholder: attach last result to user as last_result
        if hasattr(usuario, 'last_result'):
            usuario.last_result = self.resultado
        else:
            setattr(usuario, 'last_result', self.resultado)

    def guardar_(self, usuario):
        return self.guardar(usuario)

    def imprimir_calculadora(self):
        print("datos de la calculadora:")
        print(f"tipo de operacion: {self.tipo_operacion}")
        print(f"resultado: {self.resultado}")
        print(f"texto: {self.texto}")