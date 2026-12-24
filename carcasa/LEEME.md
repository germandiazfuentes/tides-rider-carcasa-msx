# Carcasa MSX para Tides-Rider + USebio

Exterior: 201 x 147 x 45 mm. `carcasa.py` es el modelo paramétrico (Python + `pip install cadquery`), `stl/` las piezas ya orientadas para imprimir.

Versión para **PROTO3 (2023)** con USebio y el módulo microSD montado en CN5, que queda dentro de la carcasa. Los taladros se han comprobado con la plantilla de papel sobre una PROTO3 real; las piezas aún no se han impreso.

Para una placa con microSD integrada (PROTO4), sin probar: etiqueta de git `proto4-sin-probar`.

## Impresión (PETG, o PLA si no se calienta; capa 0,2; 3-4 perímetros)
| Pieza | Color | Nota |
|---|---|---|
| base | gris oscuro | |
| tapa + tapa_inserto_rojo | gris oscuro / rojo | boca abajo |
| franja_plata + inserto_negro | plata / negro | boca abajo |
| franja_negra + inserto_rojo | negro brillo / rojo | boca abajo |
| placa_trasera, placa_usb | negro o gris | |
| placa_sd | negro o gris | placa_sd_ciega si no hay módulo |
| tecla_reset | rojo | |
| guia_luz_power / turbo | transparente | o fibra de 3 mm |
| separador_usebio | cualquiera | no hace falta si ya usas un separador metálico de 11 mm |
| tapa_slot_x2 | negro | imprimir 2, opcional |

Multicolor (AMS): cargar pieza e inserto a la vez y aceptar "un objeto con varias partes".
Sin AMS: no imprimir los insertos; el grabado (0,6 mm) se puede pintar.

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
