class Diciplina:
    def __init__(self, nombre, codigo, descripcion=None):
        self.nombre = nombre
        self.codigo = codigo
        self.descripcion = descripcion
        self.idDiciplina = codigo       

    def __str__(self):
        return f"{self.idDiciplina}-{self.nombre}"
