# Carcasa MSX para Tides-Rider + USebio

Exterior: 201 x 147 x 45 mm. `carcasa.py` es el modelo paramétrico (Python + `pip install cadquery`), `stl/` las piezas ya orientadas para imprimir.

Versión para **PROTO3 (2023)** con USebio y el módulo microSD montado en CN5, que queda dentro de la carcasa. Los taladros se han comprobado con la plantilla de papel sobre una PROTO3 real; las piezas aún no se han impreso.

Para una placa con microSD integrada (PROTO4), sin probar: etiqueta de git `proto4-sin-probar`.

## Impresión multicolor (Bambu Lab P2S + AMS)
Abrir **`carcasa_P2S_multicolor.3mf`** en Bambu Studio. Los textos van embutidos en las tres primeras capas de cada pieza y salen en la misma impresión, sin soportes.

| Placa | Filamentos | Tiempo | Peso |
|---|---|---|---|
| 1 Base | 1 gris oscuro | 2 h 08 | 75 g |
| 2 Tapa | 1 gris oscuro + 3 rojo | 2 h 47 | 106 g |
| 3 Franja negra, plaquitas y tapas de slot | 2 negro + 3 rojo | 1 h 21 | 46 g |
| 4 Franja plata | 4 plata + 2 negro | 35 min | 13 g |
| 5 Tecla de reset | 3 rojo | 18 min | 1 g |
| 6 Guías de luz | 5 transparente | 10 min | 1 g |

Tiempos y pesos estimados por Bambu Studio 2.9, con PETG HF, boquilla de 0,4, capa de 0,2 y placa PEI texturizada. Solo hay tres cambios de color por placa multicolor. La placa 6 usa un quinto filamento: cambiar una bobina del AMS, o usar fibra óptica de 3 mm.

Con otro filamento, cambiarlo en la lista de Bambu Studio. Conviene dejar el generador de paredes en **Arachne**: con el clásico se pierden trazos de las letras.

Primero, la placa 1 y las plaquitas de la 3, para comprobar el encaje antes de la tapa.

### Otras impresoras
Las piezas sueltas están en `stl/`, ya orientadas. Los `*_inserto_*` son los textos: cargarlos junto con su pieza como un objeto con varias partes. Con un solo color, no imprimirlos y pintar el grabado (0,6 mm). Hacen falta 2 de `tapa_slot_x2`, y `placa_sd_ciega` es para montajes sin módulo microSD.

`python proyecto_3mf.py salida.3mf` vuelve a generar el proyecto.

## Tornillería
- 4 x M3x6: PCB a la base (delantero derecho, trasero derecho y los dos junto a los slots)
- 1 x M3x10 desde abajo: delantero izquierdo, al separador metálico del USebio (hembra-hembra, 11 mm)
  - con el separador impreso: M3x25 desde abajo y tuerca encima del USebio
- 4 x M3x12 desde abajo: tapa, por los laterales de la placa
- 8 x M3x6 con arandela de 9 mm: franjas, desde dentro de la tapa
- 4 patas de goma de 10 mm

## Montaje
1. Atornillar las dos franjas a la tapa. Meter por dentro la tecla de reset y las guías de luz (gota de pegamento).
2. PCB en la base con 4 M3x6. Montar el USebio con su separador y el módulo microSD en CN5.
3. Encajar las placas trasera, USB y microSD sobre los conectores, desde fuera.
4. Bajar la tapa en vertical y poner los 4 M3x12 por debajo.

## Antes de imprimir: comprobar los taladros con papel
`plantilla_base_A4.pdf` es la base a escala 1:1 (el PNG es la misma imagen a 600 ppp).

1. Imprimir en A4 horizontal a «tamaño real» o 100 %, nunca «ajustar a la página».
2. Medir las dos reglas de la hoja: deben dar 100 mm. Si no, la hoja no sirve.
3. Poner la placa encima, componentes hacia arriba y joysticks hacia «FRONTAL», alineada con la línea azul discontinua.
4. Los cinco taladros con cruz deben quedar centrados en los agujeros de la placa, y ninguna patilla soldada debe caer sobre los cuatro círculos sin cruz (apoyos).

Negro: `base.stl`. Azul: borde y taladros del PCB según el STEP. Las zonas grises son orientativas; VGA y slots, aproximados. La hoja no comprueba alturas.

Si se modifica la base, `python plantilla.py` vuelve a generar la plantilla.
