# Miguel de Oviedo to Philip II in cipher, Genoa, 1571: a reproducible study

**English** · [Español](README.es.md)

**Part of the series [Letters in cipher](https://github.com/coforfe/cartas-cifradas).**

> **Status:**
> - **The letter is read in full.** [Here is the reading](lectura_carta_1571_oviedo.en.md).
> - **It was already deciphered in 1571.** The archive keeps the [decipherment of the time](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3551791)
>   as a separate item. We found it after reading the letter.
> - **The key came from the signs alone**, and that decipherment confirms it: 94 % alike.
> - Notice on Cyphersolver: [5468](https://github.com/dbourdeau/cyphersolver/issues/5468). **Still needed:** to find out whether the key is already in print, and review by an expert.

**Go to:** [Context and people](#historical-context-and-people) · [What it says](#what-it-says-in-spanish-and-english) · [The key and the system](#the-key-and-the-cipher-system) · [Tests](#all-tests-in-order) · [Limits](#limits) · [Reproduce it](#how-to-reproduce-it)

## Executive summary

*Last updated: 30 December 2026.*

On 2 June 1571, four months before Lepanto, **Miguel de Oviedo**, secretary of the Spanish embassy in Genoa, wrote a letter in cipher to Philip II. He
tells him that people in French service have dealings in Savona, and that a Genoese speaks of secret agreements between the king of France and the duke
of Florence.

The letter is in the Archivo General de Simancas (EST,LEG,1401,225) and can be seen on [PARES](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3552745).
It is all in cipher except the closing: 382 signs on eighteen lines.

This is a historical and linguistic study. «Cipher», «key» and «decipher» refer only to these sixteenth-century texts.

### What we know

- **The key came from counting the signs** (checked): it was saved before any decipherment was known, and gives 376 of the 381 signs that carry text.
- **The decipherment of the time confirms it** (checked): 94 % alike; the best of a thousand shuffled keys, 36 % (test 1).
- **It is an orderly cipher**: the numbers are the consonants in alphabetical order and a small mark gives the vowel.
- **Oviedo used it in more letters of 1571** (checked): 13 May, 1 July and 6 July, all three with the decipherment in the margin.

### What we do not know

- **Whether it is the «cifra general»** of Philip II, the general cipher his ministers shared. We think so (inferred).
- **Whether it is already published.** The book by J. P. Devos on the ciphers of Philip II (1950) is not online and we have not seen it. NOT VERIFIED.

## Historical context and people

**Why it was written.** Genoa was a republic allied with Spain, and its coast was the way for troops and money to Milan. The ambassador, Antonio de
Mendoza, was ill and Oviedo was handling the business. Any French move in Savona was news for the King.

**Who the Genoese is.** Oviedo believes he is «the brother of Gregueto». Another letter of his, of 25 May, speaks of
[Hierónimo Justiniano](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3551686) and of his brother, Colonel Gregueto: in return for some
favour, he offered to reveal a plan of the king of France against Spain. In June Oviedo already distrusts him.

**What happened next.** On [6 July](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3552154) Oviedo sends the King a memorandum by Justiniano
and asks for care in Hesdin and Arras. In the margin somebody at court notes: «Desto converná dar aviso al duque de Alba» (the duke of Alba should be
told of this).

**The cipher under suspicion.** On [9 June 1571](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3552742), a week after this letter, Francés
de Álava, ambassador in France, asks his colleague in Genoa to hold «the general cipher as condemned for ever, because I am certain that it is
corrupted». On [1 July](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/3551911) Oviedo tells the King, and the margin answers: «Ya se ha
hecho» (it has been done).

**Who is who**

- *Writes:* **Miguel de Oviedo**, secretary of the Spanish embassy in Genoa.
- *Receives:* **[Philip II](https://en.wikipedia.org/wiki/Philip_II_of_Spain)**.
- *The Doge:* **[Paolo Giustiniani Moneglia](https://en.wikipedia.org/wiki/Paolo_Giustiniani_Moneglia)**, who ruled Genoa until October 1571.
- *Ludovico Virago:* **[Ludovico Birago](https://it.wikipedia.org/wiki/Ludovico_Birago)**, governor of Saluzzo for the king of France.
- *The king of France:* **[Charles IX](https://en.wikipedia.org/wiki/Charles_IX_of_France)**.
- *The duke of Florence:* **[Cosimo I de' Medici](https://en.wikipedia.org/wiki/Cosimo_I_de%27_Medici)**.
- *Gregueto:* perhaps the Greghetto Giustiniani who commanded Italian troops at La Rochelle, according to
  [Treccani](https://www.treccani.it/enciclopedia/agostino-ramelli_(Enciclopedia-Italiana)/) (inferred).

## What it says, in Spanish and English

The whole letter. Everything is in cipher. In brackets, the words written with a single sign. Spelling and punctuation regularised.
With the spelling of the letter: [Spanish](lectura_carta_1571_oviedo.md) · [English](lectura_carta_1571_oviedo.en.md).

| Spanish | English |
|:---|:---|
| «Ayer estuve con el dux y le dije cómo por cartas de Juan de Vargas, de Turín, entendía que [franceses] de la compañía de Ludovico Birago traían pláticas en Savona, para que mirase que allí no hubiese descuido, así en la guardia de la tierra como en el castillo.» | «Yesterday I was with the Doge and told him how, from letters of Juan de Vargas in Turin, I understood that [Frenchmen] of Ludovico Birago's company had dealings in Savona, so that he should see that there was no carelessness there, either in the guard of the town or in the castle.» |
| «Agradeciómelo, y que lo advertiría luego a sus comisarios.» | «He thanked me for it, and said he would at once warn his commissioners.» |
| «Díjome que un genovés que ha venido de [Francia] pocos días ha le ha avisado que entre el [rey de Francia] y el [duque de Florencia] hay tratos secretos, y que cada semana se despachan correos.» | «He told me that a Genoese who came from [France] a few days ago has informed him that there are secret dealings between the [king of France] and the [duke of Florence], and that couriers are sent every week.» |
| «Yo creo que éste debe ser el hermano del Gregueto. [Vuestra Majestad] mandará responderme a lo que escribí a los veinte y cinco de mayo sobre lo que había tratado conmigo.» | «I believe this must be the brother of Gregueto. May [Your Majesty] order an answer to what I wrote on the twenty-fifth of May about what he had discussed with me.» |
| «Entiendo que es hombre de ruines intenciones e inquieto, y que aquí ha vuelto a ofrecer pensiones a algunos particulares en nombre del [rey de Francia], y que puede saber muy bien las cosas de aquel [reino].» | «I understand that he is a man of bad intentions and restless, that he has again offered pensions here to some private persons in the name of the [king of France], and that he may know very well the affairs of that [kingdom].» |

*«Tratado» (discussed): the cipher says «trasado», with a clear 14; the decipherment of 1571 corrects it.*

<!-- clave -->
## The key and the cipher system

**Whose it is.** We drew it here, from the signs of the letter alone. It does not match any of the 131 tables of
[Cyphersolver](https://github.com/dbourdeau/cyphersolver) that we compared. It may be the general cipher of Philip II and be in Devos (1950), which we
have not seen.

**How it came out.** The 12 takes only two marks, one fifteen times and the other twice: that is what q does in Spanish (*que*, *qui*). Counting from
there in alphabetical order, 8, 10, 13 and 14 are l, n, r and s, the consonants that close a syllable, and they are the ones that most often have no
mark. The rest came from frequency and from the sense.

![Four signs from the letter: 3 with a stroke above, ca; 13 with no mark, r; 15 with a stroke above, ta; 14 with no mark, s](docs/img/syllables.svg)

*«Cartas» (letters), line 1.01 of the [copy](transcripcion/copia_v3.txt). Our own drawing: the shapes are schematic.*

**The numbers are the consonant**

| Number | Value | Number | Value | Number | Value |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 2 | b | 8 | l | 13 | r |
| 3 | c, ç | 9 | m | 14 | s |
| 4 | d | 10 | n | 15 | t |
| 6 | g | 11 | p | 16 | x |
| 7 | h | 12 | qu | Σ | v |
| q with a straight foot | ñ (3) | | | | |

**The mark gives the vowel.** With no mark, the consonant stands alone.

| Mark | Vowel |
|:---:|:---:|
| stroke above | a |
| stroke below | e |
| dot above | i |
| cross on the right | o |
| tail of a p on the right | u |

**Vowels on their own** (no mark)

| Vowel | Signs |
|:---:|:---:|
| a | 17 · 18 · 19 |
| e | 20 |
| i | 23 · 24 |
| o | 26 · 27 |
| y | triangle on a foot (also with a mark: ya, ye, yo) |

**Groups of consonants** (the same high numbers, now with a vowel mark; also in alphabetical order)

| Sign | Value | Sign | Value | Sign | Value |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 18 | br | 23 | fr (1) | 28 | tr |
| 19 | ch | 25 | gr | Z with a tail | ll |
| 21 | cr | 26 | pl | e with a tail | rr |
| M with the tail of a p | ff | N with the tail of a p | ju | t | ss |

**Whole words.** The numbers have a line above them.

| Sign | Value | Sign | Value |
|:---:|:---:|:---:|:---:|
| 62 | negocio (1) | cor | franceses (2) |
| 80 | duque de Florencia (2) | cur | Francia (2) |
| 93 | reino | li | Vuestra Majestad (2) |
| 96 | rey de Francia | | |

**An N between dots** cancels the sign before it.

*(1): it occurs only in the letter of 1 July, and its margin gives it. (2): given by the decipherment of the time. (3): it occurs once, with a dot, in «compañía»; the sense and the decipherment call for it. The numbers 5 and 22 do not occur in
the two letters copied; by their place they should be f and e, unchecked.*

**How certain it is.** Of the 381 signs that carry text, 376 (99 %) are read with the table closed before the decipherment was known; 4 are given by
that decipherment, and one, the ñ, by the sense and the decipherment. None is left unread. Whoever enciphered it made two slips: «trasado» for «tratado» and «do Francia» for «de Francia».
Here it is [sign by sign](resultados/lectura_por_signos_v3.txt).
<!-- /clave -->

## Recent changes and conclusions

### One sign corrected: the ñ of «compañía» · 30 December 2026

- Dan Bourdeau's review on Cyphersolver pointed it out ([notice 5468](https://github.com/dbourdeau/cyphersolver/issues/5468)): the sign we had copied as a 9 gave «compamia».
- Looked at again on PARES, it is not a 9. It is a q with a straight foot and a dot above: probably «ñi». The reading does not change; the copy, the table and the count do, in new files.
- In «venido do Francia» the signs are copied correctly: the slip belongs to whoever enciphered the letter.

### The letter is read, and the decipherment of 1571 confirms it · 30 December 2026

- The key came from counting the signs, with no ordinary words to help.
- The chancery's decipherment then turned up in the same bundle, as a separate item. It agrees almost letter for letter.
- The same bundle tells why the general cipher was changed that summer: France was suspected of knowing it.

## All tests, in order

| Test | Question | Result | Measure |
|:---:|:---|:---:|:---:|
| 1 | Does the closed key match the decipherment of 1571? | Yes | 94 % alike; the best of a thousand shuffled keys, 36 %; p = 0.001 |
| Check | Does it work on the letter of 1 July? | Yes | 41 of 44 signs with the closed key; the margin gives the other 3 |

100 % would be the same text letter for letter. Details and limits in [`informe_oviedo.md`](informe_oviedo.md) (in Spanish).

## Limits

- **This is not a letter without an earlier reading.** It was deciphered in 1571. What is ours is the key drawn from the signs, the comparison and the
  annotated reading.
- **No lines were set aside** before looking for the key. The independent check is the decipherment, which we did not know.
- **The measure of test 1 was chosen after** seeing the decipherment, and there was no sealed prediction.
- **The check on the letter of 1 July is not blind:** the margin is on the same page.
- **A single reader**, a Claude model, copied the signs. There is no second independent copy.
- **The photographs are not here.** They were looked at in the PARES viewer, without downloading them.

## How to reproduce it

The programs only read the transcriptions of these letters. See [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md).

```bash
python3 -I analisis/prueba1_descifrado_epoca.py .
python3 -I analisis/leer.py . transcripcion/copia_v3.txt
python3 -I analisis/leer.py . transcripcion/carta_1401_142_v1.txt
python3 -I analisis/dibujo_cifra.py .
```

## Licence and credits

- **Documents and images:** Ministerio de Cultura, Archivo General de Simancas, EST,LEG,1401, PARES. Documents in the public domain.
- **The letter is in the catalogue** of [Cyphersolver](https://github.com/dbourdeau/cyphersolver), a project by Dan Bourdeau (entry 754).
- **This work:** code under the MIT licence ([LICENSE](LICENSE)); text, figures and results under CC BY 4.0 ([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md)).
- Transcription, key and reading made with Claude Code (Claude, by Anthropic), directed by the author.
