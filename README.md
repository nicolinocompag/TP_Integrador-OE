README - Chatbot de Alta de Proveedores

Empresa: Constructora SRL

Autor: Nicolas Compagnucci

Proyecto académico - Trabajo Integrador para la materia Organización Empresarial



\------------------------------------------------------------

DESCRIPCIÓN

\------------------------------------------------------------

Este proyecto implementa un chatbot de simulación para el

proceso de alta de proveedores en la empresa Constructora SRL.

El sistema solicita datos básicos de la empresa y los registra

en una base de datos simulada en formato CSV.



\------------------------------------------------------------

REQUISITOS

\------------------------------------------------------------

\- Python 3 (cualquier versión moderna, no se requiere versión específica).

\- Librerías estándar incluidas en Python: csv, os, re, sys.

\- No se necesitan dependencias externas.



\------------------------------------------------------------

INSTALACIÓN

\------------------------------------------------------------

1\. Descargar el proyecto y ubicarlo en cualquier carpeta.

2\. Asegurarse de que el archivo "proveedores.csv" dentro de la

&#x20;  carpeta "data/" esté vacío al inicio.

3\. No se requiere instalación adicional.



\------------------------------------------------------------

EJECUCIÓN

\------------------------------------------------------------

Desde cualquier directorio, ejecutar el siguiente comando:



&#x20;  python3 src/main.py



El programa mostrará un mensaje de bienvenida y guiará al usuario

en el proceso de alta de proveedores.



\------------------------------------------------------------

USO

\------------------------------------------------------------

El chatbot solicitará los siguientes datos:



1\. Razón Social

&#x20;  - Solo letras, números y espacios (se permiten acentos y ñ).

&#x20;  - No se aceptan símbolos como -, ., \&.

&#x20;  - No puede estar duplicada en la base de datos.



2\. CUIT

&#x20;  - Debe contener exactamente 11 dígitos numéricos.

&#x20;  - Se puede ingresar con o sin guiones/puntos.

&#x20;  - No puede estar duplicado en la base de datos.



3\. Tipo de Servicio

&#x20;  - Opción 1: Materiales

&#x20;  - Opción 2: Transporte

&#x20;  - Opción 3: Servicios de obra



El proceso puede cancelarse en cualquier momento escribiendo:

&#x20;  salir



\------------------------------------------------------------

EJEMPLO DE INTERACCIÓN

\------------------------------------------------------------

👤 PROVEEDOR (Razón Social, o escribí 'salir' para cancelar): Ruta 66 SRL

👤 PROVEEDOR (CUIT, 11 números sin guiones, o escribí 'salir' para cancelar): 20123456789

👤 PROVEEDOR (opción 1/2/3, o escribí 'salir' para cancelar): 1



🤖 CHATBOT: ¡Listo, Ruta 66 SRL! Tu empresa fue dada de alta exitosamente

como proveedor de Constructora SRL.

&#x20;  📋 CUIT registrado: 20123456789

&#x20;  📋 Tipo de servicio: Materiales

&#x20;  📋 Base de datos: data/proveedores.csv



\------------------------------------------------------------

ESTRUCTURA DEL PROYECTO

\------------------------------------------------------------

Proyecto/

&#x20; ├── data/

&#x20; │   └── proveedores.csv   -> base de datos simulada

&#x20; └── src/

&#x20;     └── main.py           -> archivo principal, punto de entrada



\------------------------------------------------------------

LICENCIA

\------------------------------------------------------------

Este proyecto no posee licencia. Uso académico exclusivo.



