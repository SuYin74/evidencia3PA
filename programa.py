class GrupKpop:
    def __init__(self, nombre, agencia, integrantes, debut, fandom, concepto):
        self.nombre=nombre
        self.agencia=agencia
        self.integrantes=integrantes
        self.debut=debut
        self.fandom=fandom
        self.concepto=concepto

    def cambio_agencia(self, nueva_agencia):
        self.agencia=nueva_agencia
        print(f"{self.nombre} ahora es parte de {nueva_agencia}")
    
    def cambio_concepto(self, nuevo_concepto):
        self.concepto=nuevo_concepto
        print(f"{self.nombre} ha regresado con un concepto {self.concepto}")


    def info(self):
        print(f"Grupo: {self.nombre}")
        print(f"Agencia: {self.agencia}")
        print(f"Integrantes: {self.integrantes}")
        print(f"Año debut: {self.debut}")
        print(f"Nombre fandom: {self.fandom}")

grupo = GrupKpop(
    nombre="Aespa",
    agencia="SM Entertainment",
    integrantes=["Karina", "Winter", "Ningning", "Giselle"],
    debut=2020,
    fandom="MY",
    concepto="Cyberpunk"
)
    
grupo.cambio_agencia("Hive Entertainment")

grupo.cambio_concepto("Futurista")

grupo.info()


