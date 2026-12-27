# 2. Header
Ambas páginas. Relevado el 2026-12-27. Medidas en px CSS. Capturas en `../screens/`.

## 1440
- Franja roja `#da2128`, 62 de alto, bajo la barra negra. Ancho completo, padding lateral 15.
- Logo 85x44 en x=15.
- Menú centrado: HOMBRES, MUJERES, NIÑOS, EQUIPO, OUTLET. 12px/700 mayúsculas, blanco, padding 19/18.
- Buscador: caja 300x48 en x=1017, borde 1px `#c2c2c2`, radio 1, texto "¿Qué estas buscando?" blanco con lupa (tamaño de ese texto: no medido).
- Íconos cuenta y carro 24x24. Contador: círculo 20x20 `#222`, número blanco 12px, sobre la esquina superior derecha del carro (muestra 0).

### Menú desplegable (hover)
- Panel 1300x401 (Hombres) o 151 de alto (Equipo), en x=35, y=105. Fondo `#f4f4f4`, borde superior 1px `#efefef`, sombra `0 0 3px rgba(0,0,0,.1)`, transición 0,3 s.
- 6 columnas en Hombres. Títulos en mayúsculas y negrita oscura (a la vista, no medidos). Enlaces 13px/400 `#878787`, lh 22,75.
- Hover de enlaces y de ítems del menú, y foco por teclado: no observado.

### Buscador abierto
Capa a pantalla completa `rgba(0,0,0,.95)`, campo 550x40 en y=145, 20px, tracking 2, placeholder "Buscar...", recibe el foco solo y sin contorno. Cerrar: X arriba a la derecha. Sugerencias: no observado (no se escribió ni envió nada).

### Scroll
**Queda fijo**: la franja roja (62) se pega arriba con sombra `0 0 3px rgba(0,0,0,.5)`; la barra negra se va. Visto en categoría y ficha.

## 390
- Barra negra 43 + franja roja 61. Hamburguesa 30x16 a la izquierda, logo 85x45 centrado, lupa y carro a la derecha (sin ícono de cuenta).
- **No queda fijo** al hacer scroll.
- Buscador: misma capa, campo 360x40.

### Menú móvil
- Panel 336x844 desde la izquierda, blanco, sombra `0 0 5px rgba(50,50,50,.75)`, transición 0,3 s.
- Pestañas "Menú" (blanca, texto `#272727`) y "Cuenta" (`#222`, texto blanco), 112x67, 12px/600.
- Ítems 41 de alto, 14px/700 mayúsculas `#575757`, borde inferior 1px `#ddd`, padding 10/15. "+" a la derecha; abierto muestra "−".
- Segundo nivel: sangría 10, 14px/400.
- Cerrar: botón 40x40 `#ff0000` con X blanca, fuera del panel.
- "Cuenta": Mi Cuenta, Mi lista de deseos, Crear Cuenta, Ingresar.
- Defecto visible: los "+" de Polar, Tops, Calzado y New Arrivals quedan desalineados.

El panel del minicarro no se relevó (fuera de alcance).
Capturas: `header-*.png`.
