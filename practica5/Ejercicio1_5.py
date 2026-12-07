def operation_logger(func):

    def wrapper(operation, *args, **kwargs):
        result = func(operation, *args, **kwargs)
        print(f"[LOG] Operacion: {operation.__name__} , entradas={args}, resultado = {result}")
        return result
    return wrapper

add = lambda *args: sum(args)
subtract = lambda a,b: a-b

def _multiply_values(values):
    total = 1
    for i in values:
        total *= i
    return total

multiply = lambda *args: _multiply_values(args)
divide = lambda  a,b: None if b==0 else a/b

@operation_logger
def math_operation(operation, *args,**kwargs):
    if operation is divide and len(args) >= 2 and args[1]==0:
        print("Divion entre 0")
        return None
    else:
        return operation(*args)

def main():
    """Ejecuta las pruebas del ejercicio."""
    math_operation(add, 5, 3)
    math_operation(subtract, 10, 4)
    math_operation(multiply, 2, 6)
    math_operation(divide, 15, 3)
    math_operation(divide, 10, 0)
    math_operation(add, 1, 2, 3, 4, 5)


if __name__ == "__main__":
    main()

