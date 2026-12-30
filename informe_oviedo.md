# Informe: la carta de Miguel de Oviedo de 2 de junio de 1571

## En pocas líneas
- **La carta se lee entera.** La tabla salió solo de los signos y quedó guardada antes de conocer ningún descifrado (commit `f7f50db`).
- **Ya estaba descifrada en su época.** El mismo legajo guarda el descifrado de la cancillería (EST,LEG,1401,137, PARES 3551791), catalogado aparte. Lo encontramos después de leer la carta. No es, por tanto, una carta sin lectura anterior.
- **El descifrado confirma la tabla:** parecido de letras 0,94; la mejor de 1.000 tablas barajadas, 0,36.
- La misma cifra está en otras tres cartas de Oviedo de 1571, las tres con su descifrado al margen.

## Los documentos
| Documento | Fecha | Qué es | Qué se ha hecho |
|:---:|:---:|---|---|
| 1401,225 | 2-6-1571 | La carta, en cifra | Copiada y leída entera |
| 1401,137 | 2-6-1571 | Su descifrado de la época | Copiado y cotejado |
| 1401,142 | 1-7-1571 | Tres renglones de cifra, con el margen | Copiada y leída entera |
| 1401,121 | 13-5-1571 | Seis renglones de cifra, con el margen | Comprobado el comienzo |
| 1401,154 | 6-7-1571 | Dos páginas de cifra, con el margen | Leído el margen de la primera; comprobado el comienzo de la cifra |
| 1401,110, 122 y 129 | 25-3, 17-5 y 25-5-1571 | Descifrados de otras tres cartas | Leído el del 25 de mayo; los otros, solo vistos. Originales en cifra, no localizados |
| 1401,224 | 9-6-1571 | Francés de Álava, en claro, sobre la cifra general | Leída |

De otras 28 cartas de Oviedo de 1571 se ha mirado solo la primera página, en miniatura, y está en claro. La 1401,113 no se puede abrir: el visor da error. Sin mirar: las copias de cartas a otras personas (1401,115, 116, 153, 162 y 171).

## Cómo funciona la cifra
- El **número** es la consonante, en orden alfabético: 2 b, 3 c, 4 d, 6 g, 7 h, 8 l, 9 m, 10 n, 11 p, 12 qu, 13 r, 14 s, 15 t. El 16 es x.
- La **marca** es la vocal: `'` a, `;` e, `*` i, `+` o, `p` u. Sin marca, la consonante sola.
- **Vocales sueltas:** 17, 18 y 19 a; 20 e; 23 y 24 i; 26 y 27 o. Triángulo con pie, y; Σ, v.
- **Grupos**, también en orden alfabético y con las mismas marcas: 18 br, 19 ch, 21 cr, 23 fr, 25 gr, 26 pl, 28 tr. Signos propios para ll, rr y ss.
- **Palabras:** números altos con raya encima (62 negocio, 80 duque de Florencia, 93 reyno, 96 rey de Francia) y grupos de letras (cor franceses, cur Francia, li V. M.d).
- `.N.` anula el signo anterior (2.02).

El 5 y el 22 no salen en las dos cartas copiadas; por el orden les tocarían la f y la e, sin comprobar. Como vocales, el 19, el 23, el 24 y el 27 salen una sola vez cada uno.

## Cómo se obtuvo
1. El 12 lleva solo dos marcas, `;` quince veces y `*` dos: es lo que hace la q en castellano (que, qui).
2. Contando en orden alfabético desde el 12, los números 8, 10, 13 y 14 son l, n, r y s, las consonantes que cierran sílaba. Son justo las que van sin marca.
3. Las otras marcas salen por frecuencia, y el resto por el sentido.

## Pruebas
### Prueba 1 · La tabla cerrada frente al descifrado de la época (2026-12-30)
- **Script:** `analisis/prueba1_descifrado_epoca.py`. **Semilla:** 20420001. **Resultado:** `resultados/prueba1_descifrado_epoca.json`.
- **Resultado:** 0,940; mediana de las barajadas 0,143; la mejor, 0,356; p = 0,001.
- **Diferencias:** seis sitios con palabras en un solo signo, que la tabla v1 no daba, y variantes de escritura (advirtiría/advertiría, offrescer/offrecer, trasado/tratado).
- **Límite:** la tabla se cerró después de leer la carta entera; no se apartaron renglones antes, como pedía el método. La comprobación independiente es el descifrado, que no se conocía. La medida se eligió después de verlo.

### Cotejo · La carta de 1 de julio (1401,142)
Con la tabla v1 se leen 41 de sus 44 signos: «y a ninguno de llos comunicaré los [negocio]s que se me escrivieren en ci[fra], ni secretos, como [V. M.d] lo manda». No es a ciegas: el margen está en la misma página.

## Recuento
381 signos con texto y uno anulado. 376 (98,7 %) los da la tabla v1; 4 (franceses, Francia, duque de Florencia, V. M.d), el descifrado de la época; y uno (ñi, en «compañía»), el sentido y ese descifrado. Ninguno queda sin leer.

**Corrección del 2026-12-30.** Hasta la copia v2, el segundo signo de 1.03 estaba copiado como `9*`, que da «compamia». Lo señaló la revisión de Cyphersolver (aviso 5468). Mirado otra vez en PARES, hasta 18 aumentos, es una q con el pie recto y un punto encima; los otros diez 9 mirados en esa página tienen el rabo curvo. Están en archivos nuevos la copia (`copia_v3.txt`), la tabla (`tabla_v3.py`) y la lectura (`lectura_por_signos_v3.txt`). El recuento anterior era 377. Quien miró ya conocía la lectura. La prueba 1 no se ha repetido: usa la copia v1, tal como estaba.

**Por palabras,** la revisión de Cyphersolver cuenta 158 de 161 (98,1 %), antes de esta corrección. Los otros dos huecos son descuidos de quien cifró: «trasado» (1.13) y «do Francia» (1.08).

## ¿Es la «cifra general»?
- **Comprobado:** el 9 de junio de 1571 Francés de Álava pide al embajador en Génova que dé «por condenada perpetuamente la cifra general, porque yo tengo por cierto que está adulterada» (1401,224). El 1 de julio Oviedo escribe al rey que «conviene mudarse la cifra general», y al margen se anota «ya se ha hecho».
- **Inferido:** la cifra de estas cartas puede ser esa cifra general, porque es la que Oviedo usa con el rey en esas semanas. Las cartas no lo dicen.
- **NO VERIFICADO:** si la tabla está publicada. J. P. Devos, *Les chiffres de Philippe II* (1950), recoge las cifras generales y no lo hemos podido ver. No coincide con ninguna de las 131 tablas de Cyphersolver comparadas.

## Lo que no se ha hecho
- No se ha descargado ninguna imagen: todo se ha mirado en el visor de PARES.
- No hay segunda copia independiente. Faltan por copiar enteras la 121 y la 154.
