# Carta en cifra de Miguel de Oviedo a Felipe II, Génova, 1571: un estudio reproducible

[English](README.md) · **Español**

**Parte de la serie [Cartas en clave](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md).**

> **Estado:**
> - **La carta se lee entera.** [Aquí está la lectura](lectura_carta_1571_oviedo.md).
> - **Ya se descifró en 1571.** El archivo guarda aparte el [descifrado de la época](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3551791).
>   Lo encontramos después de leer la carta.
> - **La clave ha salido solo de los signos**, y ese descifrado la confirma: 94 % de parecido.
> - Aviso en Cyphersolver: [5468](https://github.com/dbourdeau/cyphersolver/issues/5468). **Falta** saber si la clave ya está impresa, y que lo revise una persona experta.

**Ir a:** [Contexto y personajes](#contexto-histórico-y-personajes) · [Qué dice](#qué-dice-en-español-y-en-inglés) · [La clave y el sistema](#la-clave-y-el-sistema-de-cifrado) · [Pruebas](#todas-las-pruebas-en-orden) · [Límites](#límites) · [Reproducirlo](#cómo-reproducirlo)

## Resumen ejecutivo

*Última actualización: 30 de diciembre de 2026.*

El 2 de junio de 1571, cuatro meses antes de Lepanto, **Miguel de Oviedo**, secretario de la embajada de España en Génova, escribió a Felipe II una
carta en cifra. Le cuenta que gente al servicio de Francia anda en tratos en Savona, y que un genovés habla de acuerdos secretos entre el rey de
Francia y el duque de Florencia.

La carta está en el Archivo General de Simancas (EST,LEG,1401,225) y se ve en [PARES](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3552745).
Va toda en cifra, salvo la despedida: 382 signos en dieciocho renglones.

Este es un estudio histórico y lingüístico. «Cifra», «clave» y «descifrar» se refieren solo a estos textos del siglo XVI.

### Lo que sabemos

- **La clave salió de contar los signos** (comprobado): se guardó antes de conocer ningún descifrado y da 376 de los 381 signos con texto.
- **El descifrado de la época la confirma** (comprobado): 94 % de parecido; la mejor de mil claves barajadas, 36 % (prueba 1).
- **Es una cifra ordenada**: los números son las consonantes en orden alfabético y una marca pequeña da la vocal.
- **Oviedo la usó en más cartas de 1571** (comprobado): 13 de mayo, 1 de julio y 6 de julio, las tres con el descifrado al margen.

### Lo que no sabemos

- **Si es la «cifra general»** de Felipe II, la que compartían sus ministros. Creemos que sí (inferido).
- **Si ya está publicada.** El libro de J. P. Devos sobre las cifras de Felipe II (1950) no está en línea y no lo hemos visto. NO VERIFICADO.

## Contexto histórico y personajes

**Por qué se escribió.** Génova era una república aliada de España, y su costa, el paso de tropas y dinero hacia Milán. El embajador, Antonio de
Mendoza, estaba enfermo y Oviedo llevaba los asuntos. Cualquier movimiento francés en Savona era noticia para el Rey.

**Quién es el genovés.** Oviedo cree que es «el hermano del Gregueto». Otra carta suya, del 25 de mayo, habla de
[Hierónimo Justiniano](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3551686) y de su hermano, el coronel Gregueto: ofrecía descubrir, a
cambio de una merced, un plan del rey de Francia contra España. En junio Oviedo ya desconfía de él.

**Qué pasó después.** El [6 de julio](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3552154) Oviedo envía al Rey una memoria de Justiniano
y pide cuidado en Hesdin y Arras. Al margen, alguien de la corte anota: «Desto converná dar aviso al duque de Alba».

**La cifra, bajo sospecha.** El [9 de junio de 1571](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3552742), una semana después de esta
carta, Francés de Álava, embajador en Francia, pide a su colega de Génova que dé «por condenada perpetuamente la cifra general, porque yo tengo por
cierto que está adulterada». El [1 de julio](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3551911) Oviedo se lo dice al Rey, y al margen
le contestan: «Ya se ha hecho».

**Quién es quién**

- *Escribe:* **Miguel de Oviedo**, secretario de la embajada de España en Génova.
- *Recibe:* **[Felipe II](https://es.wikipedia.org/wiki/Felipe_II_de_Espa%C3%B1a)**.
- *El dux:* **[Paolo Giustiniani Moneglia](https://it.wikipedia.org/wiki/Paolo_Giustiniani_Moneglia)**, que gobernó Génova hasta octubre de 1571.
- *Ludovico Virago:* **[Ludovico Birago](https://it.wikipedia.org/wiki/Ludovico_Birago)**, gobernador de Saluzzo por el rey de Francia.
- *El rey de Francia:* **[Carlos IX](https://es.wikipedia.org/wiki/Carlos_IX_de_Francia)**.
- *El duque de Florencia:* **[Cosme I de Médici](https://es.wikipedia.org/wiki/Cosme_I_de_M%C3%A9dici)**.
- *El Gregueto:* quizá el Greghetto Giustiniani que mandó milicias italianas en La Rochela, según
  [Treccani](https://www.treccani.it/enciclopedia/agostino-ramelli_(Enciclopedia-Italiana)/) (inferido).

## Qué dice, en español y en inglés

La carta entera. Todo va en cifra. Entre corchetes, las palabras que se escriben con un solo signo. Ortografía y puntuación regularizadas.
Con la ortografía de la carta: [español](lectura_carta_1571_oviedo.md) · [inglés](lectura_carta_1571_oviedo.en.md).

| Español | Inglés |
|:---|:---|
| «Ayer estuve con el dux y le dije cómo por cartas de Juan de Vargas, de Turín, entendía que [franceses] de la compañía de Ludovico Birago traían pláticas en Savona, para que mirase que allí no hubiese descuido, así en la guardia de la tierra como en el castillo.» | «Yesterday I was with the Doge and told him how, from letters of Juan de Vargas in Turin, I understood that [Frenchmen] of Ludovico Birago's company had dealings in Savona, so that he should see that there was no carelessness there, either in the guard of the town or in the castle.» |
| «Agradeciómelo, y que lo advertiría luego a sus comisarios.» | «He thanked me for it, and said he would at once warn his commissioners.» |
| «Díjome que un genovés que ha venido de [Francia] pocos días ha le ha avisado que entre el [rey de Francia] y el [duque de Florencia] hay tratos secretos, y que cada semana se despachan correos.» | «He told me that a Genoese who came from [France] a few days ago has informed him that there are secret dealings between the [king of France] and the [duke of Florence], and that couriers are sent every week.» |
| «Yo creo que éste debe ser el hermano del Gregueto. [Vuestra Majestad] mandará responderme a lo que escribí a los veinte y cinco de mayo sobre lo que había tratado conmigo.» | «I believe this must be the brother of Gregueto. May [Your Majesty] order an answer to what I wrote on the twenty-fifth of May about what he had discussed with me.» |
| «Entiendo que es hombre de ruines intenciones e inquieto, y que aquí ha vuelto a ofrecer pensiones a algunos particulares en nombre del [rey de Francia], y que puede saber muy bien las cosas de aquel [reino].» | «I understand that he is a man of bad intentions and restless, that he has again offered pensions here to some private persons in the name of the [king of France], and that he may know very well the affairs of that [kingdom].» |

*«Tratado»: la cifra dice «trasado», con un 14 claro; el descifrado de 1571 lo corrige.*

<!-- clave -->
## La clave y el sistema de cifrado

**De quién es.** La hemos sacado aquí, solo de los signos de la carta. No coincide con ninguna de las 131 tablas de
[Cyphersolver](https://github.com/dbourdeau/cyphersolver) que hemos comparado. Puede ser la cifra general de Felipe II y estar en Devos (1950), que no
hemos visto.

**Cómo salió.** El 12 lleva solo dos marcas, una quince veces y otra dos: es lo que hace la q en castellano (*que*, *qui*). Contando desde ahí en orden
alfabético, 8, 10, 13 y 14 son l, n, r y s, las consonantes que cierran sílaba, y son las que más salen sin marca. Lo demás vino por frecuencia y
por el sentido.

![Cuatro signos de la carta: 3 con trazo encima, ca; 13 sin marca, r; 15 con trazo encima, ta; 14 sin marca, s](docs/img/silabas.svg)

*«Cartas», renglón 1.01 de la [copia](transcripcion/copia_v3.txt). Dibujo propio: las formas son esquemáticas.*

**Los números son la consonante**

| Número | Vale | Número | Vale | Número | Vale |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 2 | b | 8 | l | 13 | r |
| 3 | c, ç | 9 | m | 14 | s |
| 4 | d | 10 | n | 15 | t |
| 6 | g | 11 | p | 16 | x |
| 7 | h | 12 | qu | Σ | v |
| q con pie recto | ñ (3) | | | | |

**La marca da la vocal.** Sin marca, la consonante va sola.

| Marca | Vocal |
|:---:|:---:|
| trazo encima | a |
| trazo debajo | e |
| punto encima | i |
| cruz a la derecha | o |
| rabo de p a la derecha | u |

**Vocales sueltas** (sin marca)

| Vocal | Signos |
|:---:|:---:|
| a | 17 · 18 · 19 |
| e | 20 |
| i | 23 · 24 |
| o | 26 · 27 |
| y | triángulo con pie (también con marca: ya, ye, yo) |

**Grupos de consonantes** (los mismos números altos, ahora con marca de vocal; también en orden alfabético)

| Signo | Vale | Signo | Vale | Signo | Vale |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 18 | br | 23 | fr (1) | 28 | tr |
| 19 | ch | 25 | gr | Z con rabo | ll |
| 21 | cr | 26 | pl | e con rabo | rr |
| M con rabo de p | ff | N con rabo de p | ju | t | ss |

**Palabras enteras.** Los números llevan una raya encima.

| Signo | Vale | Signo | Vale |
|:---:|:---:|:---:|:---:|
| 62 | negocio (1) | cor | franceses (2) |
| 80 | duque de Florencia (2) | cur | Francia (2) |
| 93 | reino | li | Vuestra Majestad (2) |
| 96 | rey de Francia | | |

**Una N entre puntos** anula el signo anterior.

*(1): solo sale en la carta del 1 de julio, y lo da su margen. (2): lo da el descifrado de la época. (3): sale una vez, con punto, en «compañía»; lo piden el sentido y el descifrado. El 5 y el 22 no salen en las dos cartas copiadas;
por el orden les tocarían la f y la e, sin comprobar.*

**Cuánta seguridad hay.** De los 381 signos con texto, 376 (99 %) se leen con la tabla cerrada antes de conocer el descifrado; 4 los da ese
descifrado, y uno, la ñ, el sentido y el descifrado. Ninguno queda sin leer. Quien cifró tuvo dos descuidos: «trasado» por «tratado» y «do Francia» por «de Francia».
Está [signo a signo](resultados/lectura_por_signos_v3.txt).
<!-- /clave -->

## Cambios recientes y conclusiones

### Corregido un signo: la ñ de «compañía» · 30 de diciembre de 2026

- Lo señaló la revisión de Dan Bourdeau en Cyphersolver ([aviso 5468](https://github.com/dbourdeau/cyphersolver/issues/5468)): el signo que habíamos copiado como un 9 daba «compamia».
- Mirado otra vez en PARES, no es un 9. Es una q con el pie recto y un punto encima: probablemente «ñi». La lectura no cambia; cambian la copia, la tabla y el recuento, en archivos nuevos.
- En «venido do Francia» los signos están bien copiados: el descuido es de quien cifró.

### La carta se lee, y el descifrado de 1571 lo confirma · 30 de diciembre de 2026

- La clave salió de contar los signos, sin palabras en claro que ayudaran.
- Después apareció en el mismo legajo el descifrado de la cancillería, catalogado aparte. Coincide casi letra por letra.
- El mismo legajo cuenta por qué se cambió la cifra general aquel verano: se sospechaba que Francia la conocía.

## Todas las pruebas, en orden

| Prueba | Pregunta | Resultado | Medida |
|:---:|:---|:---:|:---:|
| 1 | ¿Coincide la clave cerrada con el descifrado de 1571? | Sí | parecido del 94 %; la mejor de mil barajadas, 36 %; p = 0,001 |
| Cotejo | ¿Sirve en la carta del 1 de julio? | Sí | 41 de 44 signos con la clave cerrada; los otros 3 los da el margen |

100 % sería el mismo texto letra por letra. Detalle y límites en [`informe_oviedo.md`](informe_oviedo.md).

## Límites

- **No es una carta sin lectura anterior.** Se descifró en 1571. Lo nuestro es la clave sacada de los signos, el cotejo y la lectura comentada.
- **No se apartaron renglones** antes de buscar la clave. La comprobación independiente es el descifrado, que no conocíamos.
- **La medida de la prueba 1 se eligió después** de ver el descifrado, y no hubo predicción sellada.
- **El cotejo del 1 de julio no es a ciegas:** el margen está en la misma página.
- **Un solo lector**, un modelo de Claude, copió los signos. No hay segunda copia independiente.
- **Las fotos no están aquí.** Se han mirado en el visor de PARES, sin descargarlas.

## Cómo reproducirlo

Los programas solo leen las transcripciones de estas cartas. Ver [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md).

```bash
python3 -I analisis/prueba1_descifrado_epoca.py .
python3 -I analisis/leer.py . transcripcion/copia_v3.txt
python3 -I analisis/leer.py . transcripcion/carta_1401_142_v1.txt
python3 -I analisis/dibujo_cifra.py .
```

## Licencia y créditos

- **Documentos e imágenes:** Ministerio de Cultura, Archivo General de Simancas, EST,LEG,1401, PARES. Documentos en dominio público.
- **La carta está en el catálogo** de [Cyphersolver](https://github.com/dbourdeau/cyphersolver), proyecto de Dan Bourdeau (entrada 754).
- **Este trabajo:** código con licencia MIT ([LICENSE](LICENSE)); textos, figuras y resultados, con CC BY 4.0 ([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md)).
- Transcripción, clave y lectura hechas con Claude Code (Claude, de Anthropic), dirigido por el autor.
