Registro de Partidos

Aplicación web desarrollada para registrar y administrar los gastos de mis partidos de fútbol 5. Permite guardar información de cada partido, identificar la cancha utilizada y registrar quién pagó.
El proyecto surgió de una necesidad personal: contar con una herramienta sencilla para llevar un control de los gastos de los partidos que juego, evitando tener que realizar anotaciones manuales.

Funcionalidades
- Registro de partidos mediante un formulario.
- Selección de la fecha del partido.
- Registro de la cancha utilizada.
- Registro de si el pago fue realizado por mí o por otra persona.
- Registro del importe del gasto.
- Identificación de la persona que realizó el pago cuando no fue realizado por mí.
- Consulta de canchas y pagadores previamente registrados para facilitar la carga de nuevos partidos.
- Almacenamiento de la información en una base de datos MySQL.

Tecnologías utilizadas

Backend
- Python
- FastAPI

Frontend
- HTML
- CSS
- JavaScript

Base de datos
- MySQL

Herramientas
- Git
- GitHub
- Visual Studio Code

Diseño y estructura de la base de datos

Implementé una base de datos relacional en MySQL, organizada en cuatro tablas principales:

partido | Almacena los datos de cada partido, su fecha y las referencias a la cancha, el pago y el pagador. |
cancha | Almacena los nombres de las canchas. |
pagador | Almacena los nombres de las personas que realizan los pagos. |
pago | Almacena si el pago fue realizado por mí y el importe correspondiente. |

Apliqué normalización hasta la tercera forma normal (3FN), separando las entidades para reducir la redundancia de datos y facilitar su mantenimiento.

La estructura utiliza claves primarias para identificar los registros y claves foráneas para establecer las relaciones entre las tablas, manteniendo la integridad referencial de la información.

Aprendizajes y conceptos aplicados

Durante el desarrollo del proyecto trabajé con:
- Desarrollo de una API REST utilizando FastAPI.
- Comunicación entre frontend y backend mediante solicitudes HTTP.
- Operaciones CRUD y consultas a una base de datos MySQL.
- Diseño de bases de datos relacionales.
- Normalización de bases de datos y relaciones entre tablas.
- Implementación de claves primarias y foráneas.
- Manejo de datos desde JavaScript.
- Control de versiones con Git y GitHub, realizando commits durante el desarrollo.

Estado del proyecto

Proyecto funcional en desarrollo, con posibilidad de incorporar nuevas funcionalidades y mejoras en futuras versiones.

Capturas de pantalla

Formulario y sugerencias
![Formulario y sugerencias](./Captura%20de%20pantalla%20-2026-11-27%2015-48-47.png)

Registro guardado correctamente
![Confirmación de guardado](./Captura%20de%20pantalla%20-2026-11-27%2015-50-01.png)
