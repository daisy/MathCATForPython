# MathCAT

*Esta página se tradujo automáticamente (con IA) y todavía no la ha revisado ningún traductor. El original es la [versión en inglés](https://github.com/daisy/MathCATForPython/blob/main/readme.md).*

* Autor: Neil Soiffer
* Compatibilidad con NVDA: 2025.1 o posterior. Un mismo complemento funciona con NVDA de 32 y de 64 bits.
* Descargar la [versión estable (0.7.7)][1]
* Descargar la [versión candidata (0.7.9-rc.1)][2]

MathCAT sustituye a MathPlayer, porque MathPlayer ya no tiene soporte. MathCAT genera voz y braille a partir de MathML. La voz que MathCAT produce para las matemáticas se enriquece con prosodia para que suene más natural. La voz se puede navegar en tres modos con los mismos comandos que MathPlayer. Además, el nodo de navegación se indica en la línea braille.

Los idiomas soportados son: chino (simplificado), chino (tradicional), inglés, finés,
francés, alemán, griego, húngaro, indonesio, japonés, noruego, persa, polaco,
portugués (Brasil), ruso, español, sueco y vietnamita.

Los códigos braille soportados son: Nemeth, UEB Técnico, CMU (español/portugués)
y los estándares de braille francés, ruso, sueco y vietnamita.
También se soportan los estándares de braille alemán/austriaco para la notación matemática ASCIIMath y LaTeX.

Hay traducciones a otros idiomas y códigos braille en progreso.

MathCAT tiene varias opciones de configuración que controlan la voz, la navegación y el braille.
Muchas de ellas se pueden ajustar en el diálogo de opciones de MathCAT (en el menú Preferencias de NVDA).
Para más información sobre estas opciones, consulta la [documentación de MathCAT](https://nsoiffer.github.io/MathCAT/users.html) (en inglés).
La documentación incluye un enlace a [una tabla con todos los comandos de navegación de MathCAT](https://nsoiffer.github.io/MathCAT/nav-commands.html).

Nota: MathCAT es una biblioteca general para generar voz y braille a partir de MathML. Además de NVDA, la usan otros proyectos de tecnología de apoyo. Para información sobre el proyecto MathCAT en general, consulta la [página de documentación de MathCAT](https://nsoiffer.github.io/MathCAT).

Quién debería usar MathCAT:

* Quienes usan uno de los idiomas o códigos braille soportados.
* Quienes necesitan braille Nemeth de alta calidad (el Nemeth de MathPlayer se basa en la generación de Nemeth de liblouis, que tiene varios errores importantes difíciles de corregir técnicamente).
* Quienes usan Eloquence como voz.
* Quienes leen documentos PDF o HTML generados a partir de LaTeX con el etiquetado activado. Esos documentos usan una nueva característica de MathML para expresar la intención del autor, lo que puede mejorar la voz.

Quién NO debería usar MathCAT:

* Quien prefiera Access8Math (por la voz o por otras características).

## Registro de cambios de MathCAT

### Versión 0.7.9 (versión candidata 1)

Estos son los cambios desde la versión 0.7.7.

#### Novedades principales para los usuarios

* **Voz**
  * Idiomas nuevos: **japonés**, **chino simplificado** y **persa**
  * Grandes actualizaciones de **español**, **noruego**, **ruso**, **polaco**, **húngaro** y **sueco**
  * Las unidades y las monedas se reconocen y se leen mucho mejor
  * La división larga y las sumas/restas en columna se leen en todos los idiomas
* **Braille**
  * Muchas correcciones de **Nemeth**, comprobadas con los ejemplos del código Nemeth de 2022
  * **UEB** actualizado a la última Guidance for Technical Material (GTM)
  * Cobertura de **CMU** mucho mejor
  * Corregidas las letras caligráficas en todos los códigos braille
* **Navegación**
  * Los sistemas de ecuaciones se navegan ecuación por ecuación
  * Se saltan los elementos que no dicen nada
  * La división larga y las operaciones en columna se pueden navegar por dígito, fila y columna
* **Complemento de NVDA**
  * **Idioma: Automático** ahora detecta el idioma de cada expresión
  * El braille matemático se actualiza en el mismo lugar
  * Publicado en el canal **beta** de NVDA
* **Fiabilidad**
  * Las expresiones muy grandes o muy anidadas ya no pueden bloquear MathCAT ni hacer que se cierre inesperadamente

Para ver todos los detalles de esta versión y de las anteriores, consulta el [registro de cambios en inglés](https://github.com/daisy/MathCATForPython/blob/main/readme.md#mathcat-update-log).

[1]: https://github.com/daisy/MathCATForPython/releases/download/V0.7.7/MathCAT-0.7.7.nvda-addon
[2]: https://github.com/daisy/MathCATForPython/releases/download/rc-0.7.9/MathCAT-0.7.9.nvda-addon
