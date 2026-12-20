# Sistema Básico de Gestión de Restaurante (POO en Python)

**Nombre:** Marco David Tenezaca Mainato

## Descripción
Proyecto práctico de la Semana 4 de Programación Orientada a Objetos que modela un restaurante básico utilizando clases (`Producto`, `Cliente` y `Restaurante`), constructores `__init__`, representación textual con `__str__`, registro de pedidos y salida organizada por consola.

## Estructura del proyecto
- `modelos/producto.py`: define la clase `Producto` y su disponibilidad.
- `modelos/cliente.py`: define la clase `Cliente`, su mesa y el cálculo de consumos.
- `servicios/restaurante.py`: define la clase `Restaurante` para administrar el menú, clientes y asignación de pedidos.
- `main.py`: punto de entrada que instancia objetos y ejecuta la demostración.

## Reflexión sobre modularización y separación de responsabilidades
Separar las entidades (`modelos`), la lógica de operación (`servicios`) y la ejecución (`main.py`) evita archivos monolíticos difíciles de mantener. Cada módulo tiene un propósito claro: si cambian las reglas de registro o facturación se ajusta el servicio, mientras que los modelos conservan el estado de cada objeto y las importaciones mantienen el acoplamiento bajo.
