class Usuario:
    def __init__(self, nombre, id):
        self.nombre = nombre
        self.id = id

    def get_nombre(self):
        return self.nombre

    def get_id(self):
        return self.id

    def set_nombre(self, nuevo_nombre):
        self.nombre = nuevo_nombre

    def set_id(self, nuevo_id):
        self.id = nuevo_id

    def mostrar_informacion(self):
        print(f"nombre: {self.nombre}  id: {self.id}")
            
            
               
                    
    