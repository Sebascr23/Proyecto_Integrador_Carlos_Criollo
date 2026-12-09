# Proyecto_Integrador_Carlos_Criollo
El impacto de las nuevas tecnologías en la sociedad: desarrollo y proyección de soluciones informáticas

Nombre del Proyecto: Generador Seguro de Contraseñas

# Información académica:

-Estudiante: Carlos Sebastián Criollo Carreño.

-Actividad: Evaluación Contacto con el Docente.

-Carrera: Ingeniería en Ciberseguridad.

-Semestre: Primer semestre.

-Asignatura: Lógica de Programación.

-Fecha de entrega: 12/13/2026.

# Objetivo del sistema:

-Desarrollar un generador de contraseñas mediante el uso de un generador criptográficamente seguro de números aleatorios (CSPRNG) en el lenguaje de programación Python, para fortalecer la seguridad de los usuarios, reduciendo los riesgos relacionados con la seguridad de la información y el acceso no autorizado a sistemas.

# Tecnologías y herramientas utilizadas:

-Lenguaje de programación: Python 3.15.2.

-Editor de código: Visual Studio Code 1.149.0.

-Control de versiones y alojamiento: GitHub.

# Descripción de Programa:

El proyecto consiste en un generador de contraseñas aleatorio elaborado en Visual Studio Code con el programa de Python, incorporando diferentes tipos de caracteres para el uso del usuario en sus diferentes servicios o aplicaciones. A continuación, sus funcionalidades.

# Funcionalidades del programa:

El Generador Seguro de Contraseñas cuenta con las siguientes funcionalidades:

1. Solicitud de longitud: Solicita al usuario la cantidad de caracteres que desea utilizar para generar su contraseña.

2. Validación de longitud: Comprueba que la longitud ingresada se encuentre dentro del rango permitido, establecido entre 8 y 64 caracteres, mediante la condicional `if`.

3. Validación mediante repetición: Si el usuario ingresa una longitud inferior a 8 o superior a 64 caracteres, el programa muestra un mensaje recordando el rango de la longitud y solicita nuevamente el dato hasta que cumpla con el requisito, mediante el bucle `while`.

4. Generación criptográficamente segura: Utiliza el módulo `secrets` de Python y su función `secrets.choice()` para seleccionar aleatoriamente los caracteres de la contraseña.

5. Variedad de caracteres: Utiliza letras mayúsculas, minúsculas, números y caracteres especiales. También incorpora las letras ñ y Ñ, que no están incluidas en el alfabeto inglés.

6. Generación según la longitud solicitada: Construye una contraseña con exactamente la cantidad de caracteres indicada por el usuario, mediante un bucle repetitivo `for`.

7. Visualización del resultado: Muestra en la terminal la contraseña generada una vez completado el proceso, listo para el uso del usuario

# Diagramas del Programa

-Diagrama de arquitectura de componentes: Representa los componentes del Generador Seguro de Contraseñas, sus responsabilidades y la relación entre ellos, desde el usuario cuando ingresa la longitud de la contraseña desde la terminal de Visual Studio Code y recibe el resultado hasta la función generar_contrasena(longitud): que construye la contraseña combinando letras, números y caracteres especiales.

-Diagrama de Flujo: Representa la secuencia de instrucciones, procesos y decisiones del algoritmo. Muestra los pasos principales desde la solicitud de la longitud, la secuencia interna del programa, la definición de la función generar_contrasena(longitud) y continúa con la agrupación de caracteres, la creación de la contraseña y la selección repetitiva mediante secrets.choice(). Después, muestra el retorno de la función, la solicitud de longitud, la validación del rango establecido de caracteres y la presentación de la contraseña, facilitando la comprensión del sistema sin necesidad de conocer el código.
