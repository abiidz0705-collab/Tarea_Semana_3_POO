## Evaluación Práctica: Estructuras de Programación en Python

**Estudiante:**  Abigail Deleg 
**Asignatura:** Programación Orientada a Objetos  
**Ciclo Académico:** Primer Ciclo  

---

## 📋 Descripción del Proyecto
Este repositorio contiene el desarrollo práctico correspondiente a la **Semana 3**, cuyo propósito central es analizar y contrastar de forma directa las diferencias arquitectónicas entre el paradigma de **Programación Tradicional (Estructurada)** y el paradigma de **Programación Orientada a Objetos (POO)**. 

Para este análisis, se implementó una misma solución lógica basada en un sistema básico de registro de mascotas (manejando nombre, especie y edad) bajo ambos enfoques técnicos utilizando **Python**.

---

## 🛠️ Contenido del Repositorio

1. **`programacion_tradicional/`**: Solución implementada mediante un flujo lineal segmentado por funciones independientes. Captura la información a través de la interacción directa con el teclado (`input`).
2. **`programacion_poo/`**: Solución modularizada donde la entidad se abstrae en una clase (`Mascota`) dentro del archivo `mascota.py`. El archivo `main.py` actúa como el orquestador principal, encargándose de instanciar los objetos y ejecutar sus comportamientos lógicos (métodos).

---

## Reflexión Académica: Comparativa de Paradigmas

Tras la codificación e implementación de ambos modelos informáticos, se identifican diferencias fundamentales en la organización, escalabilidad y mantenimiento del software:

### 1. Organización del Código y Modularidad
En el enfoque **Tradicional**, el código se estructura alrededor de procedimientos operacionales directos (funciones). Los datos viajan de una función a otra como parámetros sueltos. Por el contrario, la **POO** permite agrupar de forma cohesiva tanto los datos (atributos) como los comportamientos (métodos) dentro de una única unidad lógica llamada **Clase**, promoviendo un orden natural y aislando las responsabilidades del software.

### 2. Gestión de Datos y Abstracción
La programación tradicional requiere un control manual estricto del estado de las variables durante el ciclo de vida del script. La POO introduce la **abstracción**, permitiendo modelar elementos del mundo real de manera intuitiva. Cada objeto creado en `main.py` (`mascota1`, `mascota2`) mantiene su propio estado de forma totalmente independiente, evitando colisiones de datos en memorias compartidas.

### 3. Escalabilidad y Mantenimiento Futuro
Si el sistema necesitara incorporar nuevas propiedades (como historial de vacunas) o nuevos procesos (como calcular dosis de medicamento), el esquema tradicional obligaría a modificar múltiples firmas de funciones globales, incrementando la fragilidad del programa. En la POO, bastaría con añadir la propiedad o el método directamente dentro de la clase `Mascota`, logrando que todos los objetos hereden la actualización automáticamente de manera limpia, segura y eficiente.