class User:
    """Representa un usuario de la biblioteca."""

    def __init__(self, name: str, user_id: str) -> None:
        """Inicializa un usuario."""
        self.__name: str = name
        self.__user_id: str = user_id
        self.__borrowed_books: list[str] = []

    @property
    def name(self) -> str:
        """Devuelve el nombre del usuario."""
        return self.__name

    @property
    def user_id(self) -> str:
        """Devuelve el ID del usuario."""
        return self.__user_id

    @property
    def borrowed_books(self) -> list[str]:
        """Devuelve la lista de ISBN prestados."""
        return self.__borrowed_books

    def __str__(self) -> str:
        """Devuelve una cadena con los datos del usuario."""
        return f"ID: {self.__user_id} | Nombre: {self.__name} | Prestados: {self.__borrowed_books}"