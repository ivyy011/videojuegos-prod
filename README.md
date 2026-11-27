# Despliegue en producción - Sistema de videojuegos

## Descripción del proyecto

En esta actividad realicé el despliegue en producción de una aplicación web para la administración de videojuegos, desarrollada con Flask y MySQL. La aplicación cuenta con un sistema de registro e inicio de sesión de usuarios, además de las funciones para agregar, consultar, editar y eliminar videojuegos.

Para realizar el despliegue utilicé Docker, Docker Compose y Gunicorn desde GitHub Codespaces, sin necesidad de instalar Docker en mi computadora.

## Tecnologías utilizadas

- Python 3.14
- Flask
- Flask-Login
- SQLAlchemy
- MySQL 8.0
- Gunicorn
- Docker
- Docker Compose
- Git y GitHub
- GitHub Codespaces

## Configuración de producción

Se creó un Dockerfile para construir la imagen de la aplicación, instalar las dependencias y ejecutar Flask mediante Gunicorn.

También se creó el archivo docker-compose.yml para administrar los contenedores de la aplicación web y la base de datos MySQL. Se configuró un volumen para conservar los datos almacenados.

## Variables de entorno

Las variables de entorno utilizadas fueron:

| Variable | Descripción |
|---|---|
| MYSQL_ROOT_PASSWORD | Contraseña del administrador de MySQL. |
| MYSQL_PASSWORD | Contraseña del usuario de la base de datos. |
| MYSQL_DATABASE | Nombre de la base de datos. |
| MYSQL_USER | Usuario de MySQL. |
| DATABASE_URL | Dirección de conexión a la base de datos. |
| SECRET_KEY | Clave de seguridad para las sesiones de Flask. |

Las contraseñas se almacenan en un archivo .env que se excluye del repositorio mediante .gitignore.

## Pasos para ejecutar la aplicación

1. Clonar el repositorio videojuegos-prod.
2. Acceder a la carpeta del proyecto.
3. Crear el archivo .env tomando como referencia el archivo .env.example y asignar contraseñas seguras a las variables.
4. Construir y levantar los contenedores con Docker Compose.
5. Acceder a http://localhost o al puerto 80 reenviado en GitHub Codespaces.
6. Registrar un usuario e iniciar sesión.

## Comandos utilizados

- `docker --version`: verificar la versión de Docker.
- `docker compose version`: verificar la versión de Docker Compose.
- `docker compose up --build -d`: construir y ejecutar los contenedores.
- `docker compose ps`: consultar el estado de los contenedores.
- `docker compose logs --tail=80 web`: consultar los errores de la aplicación.
- `docker compose exec web flask --app app db migrate`: generar una migración.
- `docker compose exec web flask --app app db upgrade`: aplicar las migraciones.
- `docker compose exec web flask --app app db current`: consultar la migración actual.
- `curl -I http://localhost`: verificar la respuesta del servidor.
- `docker compose down`: detener los contenedores.

## Problemas encontrados y soluciones

Durante el despliegue se presentó un error interno del servidor debido a que la tabla de videojuegos no existía en la nueva base de datos.

Para solucionar este problema, revisé los registros del contenedor, generé una nueva migración y la apliqué correctamente. Posteriormente, guardé los cambios en el repositorio de GitHub.

## Pruebas de funcionamiento

Se realizaron las siguientes pruebas:

| Prueba | Resultado |
|---|---|
| Registro de usuarios | Exitoso |
| Inicio de sesión | Exitoso |
| Listado de videojuegos | Exitoso |
| Creación de videojuegos | Exitoso |
| Edición de videojuegos | Exitoso |
| Eliminación de videojuegos | Exitoso |
| Cierre de sesión | Exitoso |

## Evidencias

### Ejecución de los contenedores

### Registro de usuario

### Inicio de sesión

### Listado de videojuegos

### Creación de videojuegos

### Edición de videojuegos

### Eliminación de videojuegos

## Conclusión

Con esta actividad aprendí a configurar y desplegar una aplicación web en un entorno de producción utilizando Docker y Docker Compose. También comprendí la importancia de utilizar variables de entorno para proteger las credenciales, administrar las migraciones de la base de datos y utilizar Gunicorn como servidor de producción.

El despliegue se realizó correctamente mediante GitHub Codespaces y se comprobó el funcionamiento de las principales características de la aplicación.