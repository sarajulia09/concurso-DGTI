class Alumno:
    def_int_(self, nombre, matriculas, nss, plantel, calificacion, diciplina):
        self.nombre = nombre
        self.matriculas = matriculas   
        self.nss = nss
        self.plantel = plantel

        #Logica del negocio, verificamos que este dentro del rango permitido (5 a 10)
        if calificacion < 5 or calificacion > 10:
            raise ValueError("La calificación debe estar entre 5 y 10")
            else:
                self.calificacion = calificacion  
                self.diciplina = diciplina

                #devuelve una representación legible del objeto Alumno, mostrando sus atributos principales
    def __str__(self):
        return f"Alumno: {self.nombre}, Matricula: {self.matriculas}, NSS: {self.nss}, Plantel: {self.plantel}, Calificación: {self.calificacion}, Diciplina: {self.diciplina}"