### Ejercicio 1: Login

Vamos a solicitar a un usuario que introduzca un usuario y contraseña.
El usuario va a tener 3 intentos.

Crea una clase que reciba como parámetros ese usuario y contraseña. Crea sus correspondientes getters y setters. Además,
crearemos un método llamado validate_email y validate_password. Ambos métodos validarán el usuario y la contraseña.
- Validación de usuario: 
  - Debe de llevar un @
  - Debe de tener una extensión .com
  - No puede estar vacío.
- Validación de contraseña:
  - Más de 5 caracteres.
  - No puede estar vacío.
  - Debe de tener al menos un número.
- En caso de no cumplirse alguna validación debe de lanzar un error personalizado de tipo ValueError.

1. Una vez pase estas validaciones y si no hay error, llamarás a un método login() que imprimirá "Has iniciado sesión correctamente".
2. Crea un método toString(). 