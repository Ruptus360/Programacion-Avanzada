class Book:

    def __init__(self,titulo:str="",autor:str="",isbn:str="") ->None:
        self.__titulo = titulo
        self.__autor= autor
        self.__isbn = isbn
        self.__prestado = False

    @property
    def titulo(self):
        return self.__titulo

    @titulo.setter
    def titulo(self,texto):
        self.__titulo = texto

    @property
    def autor(self):
        return self.__autor

    @autor.setter
    def autor(self,texto):
        self.__autor = texto

    @property
    def isbn(self):
        return self.__isbn

    @property
    def prestado(self):
        return self.__prestado

    @prestado.setter
    def prestado(self,valor):
        self.__prestado = valor

    def __str__(self):
        estado = "Prestado" if self.__prestado else "Disponible"
        return f"ISBN: {self.__isbn} | Título: {self.__titulo} | Autor: {self.__autor} | Estado: {estado}"
