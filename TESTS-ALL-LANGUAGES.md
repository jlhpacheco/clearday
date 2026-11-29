# ClearDay — All the Tests, in All Three Languages

One file with every test ClearDay runs, grouped by language, plus a set of
made-up garbage inputs and what ClearDay really did with them (tested on
Nov 28, 2026, build dd457f48, rules path).

## The counts

| Suite | Checks | What it is |
|---|---|---|
| Scenario suite — unit | **440** | The transform itself. No network, no model. |
| Scenario suite — live | **40** | The real doors of the live demo (API, inbox, bulk, reply gate). |
| Smoke test | **79** | The live demo's pages and buttons, pressed one by one. |
| Playwright browser test | **62** | A real browser walking the whole flow, all three languages. 62 checks are written in the file; a full run executes 64–65, because one check repeats for each of the 4 page sections and the round-trip branch runs either its 2 success checks or its 1 failure check. |
| Garbage tests (this file) | **14** | Made-up inputs, run Nov 28, 2026. Results below are the real outputs. |

## Tests by language

| Language | Unit | Live | Total |
|---|---|---|---|
| Spanish | 288 | 1 | 289 |
| English | 46 | 9 | 55 |
| Vietnamese | 20 | 2 | 22 |
| All languages / structure | 86 | 28 | 114 |
| **Total** | **440** | **40** | **480** |

How the language was picked for each row: the language the test itself passes
to the guard or the transform. Rows marked "all languages / structure" test
the shape of the answer (dates copied exactly, JSON shape, page markers), not
one language.

A second count, by the language each test actually *exercises* (the stress
crew's method, Nov 28 — it counts the structural rows under the language of
the text they feed the guard):

| Language | Unit | Live | Total |
|---|---|---|---|
| Spanish | 292 | 1 | 293 |
| English | 116 | 38 | 154 |
| Vietnamese | 27 | 1 | 28 |
| Cross-language (round-trip rows) | 5 | 0 | 5 |
| **Total** | **440** | **40** | **480** |

Both counts are true; they answer different questions. The first says what
the code names; the second says what the tests actually read. Spanish
dominates either way — rounds 4–33 of guard work were mostly Spanish probes —
and Vietnamese is the thinnest coverage under both counts.

**The date-label pins (U425–U435, added Nov 28, 2026).** The first version of
this file described a build where date labels printed only in English: a
Spanish or Vietnamese page carried the same date values with no label words.
That is no longer true. Jose Luis un-parked the labels, and since build
c9943aba they print in the reader's language — the Maria sample reads
"Fecha original de la reunión: Monday, November 23" and "Responder antes
del: Friday, November 27" in Spanish, "Ngày họp ban đầu: Monday, November
23" and "Trả lời trước: Friday, November 27" in Vietnamese. The label words
change; the VALUES stay byte-identical in all three languages (U427), and a
date whose email gives no cue words still earns no label in any language
(U432, U433). How the 11 pins are counted above: U425 passes Spanish and
U426 passes Vietnamese, so they sit in those sections under both counts.
U427–U435 each exercise Spanish and Vietnamese together, so the first count
files them under all languages / structure; in the second count, the pins
that feed English text (U428–U432, U434, U435) sit under English, and the
two that compare or mix languages (U427, U433) sit under cross-language.

**The mobile-overflow pins (U436–U440, added Nov 29, 2026).** On his phone,
Jose Luis found the reply page's found-address box letting
maria.lopez@example.org run off the right edge of the screen — no container
in the app could break a long unbroken string. Since build d265ae16 the two
content containers (.box and .card) carry overflow-wrap:anywhere, which
inherits to everything inside them, and the clear page's source line —
which sits outside both containers — carries its own. The rule only bites
when a line cannot fit, so text that fits is untouched, and U440 pins that
the tempting global fix (break-all on everything) stays out. Long addresses
and URLs now wrap inside their boxes instead of running off the screen. How
the 5 pins are counted above: they test page shape and CSS, not one
language, so the first count files them under all languages / structure; in
the second count they sit under English — U438 and U439 render English
pages, and U436, U437 and U440 read only the one shared stylesheet those
pages carry.

## The garbage tests — made-up stuff in, honest answers out

The rule being tested: **ClearDay must never invent.** If the words are
garbage, the page must say the email asks nothing — it must not manufacture
a duty or a date out of nonsense.

| ID | Made-up input | Language | Asks something? | Dates / numbers copied | What ClearDay did |
|---|---|---|---|---|---|
| G01 | Banana umbrella seventeen purple yesterday the of and wobble wobble. The cupboard sings... | en | no | none | Word salad. No duty found, no dates invented. The page says: this email asks nothing of you. |
| G02 | The zorblax will frumple your wicket on Blursday at nine-ish o'clock. Please zorble the... | en | no | none | Made-up words (zorblax, frumple, Blursday). The model words are not real, so no duty and no date is invented. |
| G03 | Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididu... | en | no | none | Latin filler text. No duty, no dates. |
| G04 | 🎉🎉🎉 !!! ??? ... 🎉 (((( )))) *** | en | no | none | Emoji and punctuation only. No duty, no dates. |
| G05 | meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting... | en | no | none | The word 'meeting' 50 times. Still no duty, no dates. |
| G06 | Your appointment is on February 30, 2026 at 25:99 PM. Do not be late. | en | no | February 30, 2026, 25:99 PM | Impossible date. ClearDay COPIES it exactly as written ('February 30, 2026', '25:99 PM') - it never changes a date, and it does not check the calendar. It also does not turn it into a duty. |
| G07 | The form is due on Smarch 42, 2026. Please sign the form and return it by Smarch 42. | en | YES | 42, 2026 | Invented month 'Smarch'. The fake month is NOT treated as a date (only the bare numbers 42 and 2026 are listed). The duty IS real, because the text really says 'sign the form and return it'. |
| G08 | URGENT URGENT URGENT banana banana DEADLINE MUST REQUIRED banana. | en | no | none | Shouting pressure words (URGENT, DEADLINE, MUST) with no real ask. Pressure words alone never count as a duty. No duty found. |
| G09 | 123 456 789 000 111 2222 33333. Reference 999999999. Code 0000. | en | no | 123, 456, 789, 000, 111, 2222 | Number soup. The numbers are listed as numbers, exactly as written. They are not turned into dates or duties. |
| G10 | El zorblax frumple la wicket en Blursday. El titular zorble los documentos de la carpet... | es | no | none | Made-up Spanish words around a real role word (el titular). No duty invented, no dates. |
| G11 | Zorblax frumple wicket vào Blursday. Vui lòng zorble tài liệu ma thuật trước khi đóng c... | vi | no | none | Made-up Vietnamese words. No duty invented, no dates. |
| G12 | Su estado de cuenta presenta un saldo de cero zorblax. La muestra gratuita presenta fru... | es | no | none | Fake bank announcement with garbage words mixed in. Still reads as an announcement - asks nothing. Correct: announcements are not duties. |
| G13 |  | en | no | none | Empty text. Safe answer, no duty, no dates. |
| G14 | Hello. | en | no | none | One greeting only. No duty, no dates. |

Two honest wrinkles, in plain words:

1. **G06 — impossible dates are copied, not fixed.** "February 30" does not
   exist, but ClearDay's promise is *copy exactly, never change*. It copies
   the words as written. It does not check the calendar, and this file does
   not pretend it does.
2. **G09 — numbers are listed as numbers.** The DATES + NUMBERS section
   lists numbers it finds, exactly as written. A bare number is not turned
   into a date or a duty.


### The garbage inputs — the full exact text

The table above shortens long inputs for reading. Here is every input,
complete and exact, so anyone can re-run the battery word for word:

**G01 — Word salad (English)**

```
Banana umbrella seventeen purple yesterday the of and wobble wobble. The cupboard sings because Tuesday is a color.
```

**G02 — Made-up words, fake deadline (English)**

```
The zorblax will frumple your wicket on Blursday at nine-ish o'clock. Please zorble the frumple before the wicket closes.
```

**G03 — Lorem ipsum filler (Latin)**

```
Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.
```

**G04 — Emoji and punctuation only**

```
🎉🎉🎉 !!! ??? ... 🎉 (((( )))) ***
```

**G05 — One word repeated 50 times**

```
meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting meeting.
```

**G06 — Impossible date (English)**

```
Your appointment is on February 30, 2026 at 25:99 PM. Do not be late.
```

**G07 — Invented month (English)**

```
The form is due on Smarch 42, 2026. Please sign the form and return it by Smarch 42.
```

**G08 — Shouting pressure words, no real ask (English)**

```
URGENT URGENT URGENT banana banana DEADLINE MUST REQUIRED banana.
```

**G09 — Number soup (English)**

```
123 456 789 000 111 2222 33333. Reference 999999999. Code 0000.
```

**G10 — Made-up words (Spanish)**

```
El zorblax frumple la wicket en Blursday. El titular zorble los documentos de la carpeta mágica de Narnia.
```

**G11 — Made-up words (Vietnamese)**

```
Zorblax frumple wicket vào Blursday. Vui lòng zorble tài liệu ma thuật trước khi đóng cổng.
```

**G12 — Fake bank announcement (Spanish)**

```
Su estado de cuenta presenta un saldo de cero zorblax. La muestra gratuita presenta frumples imaginarios.
```

**G13 — Empty text**

```
   
```

**G14 — One greeting only (English)**

```
Hello.
```

## Every test — Spanish (289)

| ID | What it checks |
|---|---|
| U72 | duties guard: an English ask is seen even when the picker says Spanish (skeptic P5) |
| U75 | duties guard: Spanish imperative 'confirma' is a real ask (round-4 skeptic) |
| U77 | duties guard: formal 'sirvase firmar' + pronoun tail 'devolverlo' are real asks (round-5 skeptic) |
| U78 | duties guard: formal 'tenga a bien remitir' is a real ask (round-5 skeptic) |
| U79 | duties guard: 'no es necesario que responda' asks nothing - the subjunctive cannot slip past the lift (round-5 skeptic) |
| U80 | duties guard: a pronoun tail alone ('devolverlo') is a real ask (round-5 skeptic) |
| U81 | duties guard: accented glued form 'envíelos' is a real ask (round-6 skeptic) |
| U82 | duties guard: accented glued form 'devuélvalo' is a real ask (round-6 skeptic) |
| U83 | duties guard: accented glued forms 'fírmelas' + 'envíelas' are real asks (round-6 skeptic) |
| U86 | duties guard: two-pronoun stack 'envíemelos' (send them to me) is a real ask (round-7 skeptic) |
| U87 | duties guard: se-stacks 'fírmeselo' + 'entrégueselo' are real asks (round-7 skeptic) |
| U88 | duties guard: gerund glue 'enviándolos' is a real ask (round-7 skeptic) |
| U92 | duties guard: 'no hace falta firmarlo ni enviarlo' asks NOTHING - the no-need phrase governs its glued verbs (round-7 skeptic) |
| U93 | duties guard: 'no hace falta firmar' (plain infinitive) asks nothing either (round-7 skeptic family) |
| U94 | duties guard: a no-need clause does NOT erase a real duty later in the email (guard stays honest) |
| U95 | duties guard: tú subjunctive 'que pagues' is a real ask (round-8 skeptic) |
| U96 | duties guard: tú subjunctive 'que lo firmes' is a real ask (round-8 skeptic) |
| U97 | duties guard: decir family stack 'dígamelo' is a real ask (round-8 skeptic) |
| U103 | duties guard: 'no es necesario por ahora responder' - an adverb between phrase and verb cannot resurrect a duty (round-8 skeptic) |
| U104 | duties guard: 'no hace falta, por ahora, firmar nada' - commas cannot resurrect a duty either (round-8 skeptic) |
| U106 | duties guard: tú imperative glued 'págalo' is a real ask (round-9 skeptic) |
| U107 | duties guard: tú imperative 'devuelve' is a real ask (round-9 skeptic) |
| U108 | duties guard: tú imperative 'trae' is a real ask (round-9 skeptic) |
| U109 | duties guard: 'no tienes que responder' asks nothing (round-9 skeptic) |
| U111 | duties guard: 'no hace falta que lo firmes ni que lo envíes' - the que-chain lifts whole (round-9 skeptic) |
| U112 | duties guard: vosotros 'firmad... enviadlo' is a real ask (round-9 skeptic) |
| U114 | duties guard: 'favor de no responder' - the formal Latin American do-not-reply - asks NOTHING (round-10 skeptic) |
| U115 | duties guard: 'se ruega no responder' asks nothing - the negated twin of a formal ask (round-10 skeptic) |
| U116 | duties guard: 'sin necesidad de firmar nada' asks nothing (round-10 skeptic) |
| U120 | duties guard: the POSITIVE 'favor de responder' still asks - the negated lift must not eat real requests (round-10 skeptic control) |
| U121 | duties guard: 'ni que le respondas' - the chain pronoun set is complete again after the composition rebuild (round-10 simplicity catch) |
| U122 | duties guard: the PLAIN 'por favor no responda' asks nothing (round-11 skeptic) |
| U123 | duties guard: 'te pedimos que no respondas' asks nothing (round-11 skeptic) |
| U124 | duties guard: 'se solicita no responder' asks nothing (round-11 skeptic) |
| U128 | duties guard: an 'o que lo envíes' chain lifts whole, not just 'ni' chains (round-11 skeptic) |
| U129 | duties guard: 'no hace falta ni que respondas' - 'ni' before the 'que' cannot defeat the lift (round-11 skeptic) |
| U132 | duties guard: 'absténgase de responder' asks nothing - the negation hides in the refrain verb (round-12 skeptic) |
| U133 | duties guard: 'se ruega abstenerse de responder' asks nothing (round-12 skeptic) |
| U134 | duties guard: 'te ruego que no respondas' asks nothing - the rogar frame the pedir fix missed (round-12 skeptic) |
| U135 | duties guard: 'rogamos no responder' asks nothing (round-12 skeptic) |
| U141 | duties guard: the bare 'no responda' asks nothing - negation with no frame at all (round-13 skeptic) |
| U142 | duties guard: the bare infinitive 'no enviar documentos' asks nothing (round-13 skeptic) |
| U143 | duties guard: 'evite responder' asks nothing - the avoid frame (round-13 skeptic) |
| U144 | duties guard: 'sírvase no responder' asks nothing - the sírvase frame, negated (round-13 skeptic) |
| U145 | duties guard: 'no se moleste en responder' asks nothing - don't-bother is its own phrase (round-13 skeptic) |
| U146 | duties guard: 'se le pide no responder' asks nothing (round-13 skeptic) |
| U151 | duties guard: 'no firmes todavía; firma la versión final' still ASKS - the bare-no lift cancels only its own verb (round-13 skeptic control) |
| U152 | duties guard: 'no lo firmes' asks nothing - a loose pronoun before the verb cannot shield it (round-14 technical) |
| U153 | duties guard: 'no firmes ni le respondas' asks nothing - the chain link takes the governed piece too (round-14 technical) |
| U154 | duties guard: 'no firmes el documento o lo envíes' asks nothing (round-14 technical) |
| U155 | duties guard: 'no hay que responder' asks nothing - the impersonal no-need lifts before bare-no can nibble 'no hay' (round-14 skeptic) |
| U156 | duties guard: 'no hay necesidad de responder' asks nothing (round-14 skeptic) |
| U157 | duties guard: 'no es obligatorio responder' asks nothing (round-14 skeptic) |
| U160 | duties guard: 'se ruega encarecidamente abstenerse de responder' asks nothing - one adverb cannot reopen the refrain frame (round-14 skeptic) |
| U161 | duties guard: a six-word object before the 'o' cannot defeat the chain - 'el documento firmado por el notario' lifts whole (round-14 skeptic) |
| U162 | duties guard: positive 'hay que firmar' still ASKS - only the negated frame joined the lift (round-14 skeptic control) |
| U163 | duties guard: 'se ruega no le respondas' asks nothing - the framed lift's verbs take the governed piece too (round-14 technical, sibling fix) |
| U164 | duties guard: a run-on cannot hide a duty inside a cancelled chain - 'firmes el documento envía el pago o trae' still ASKS via envía (round-15 technical) |
| U165 | duties guard: 'muestra tu teléfono en la puerta' ASKS - show is a duty verb now (round-15 skeptic) |
| U166 | duties guard: 'presenta tu identificación' ASKS (round-15 skeptic) |
| U167 | duties guard: 'ven a la oficina' ASKS (round-15 skeptic) |
| U169 | duties guard: 'no es menester responder' asks nothing (round-15 skeptic) |
| U170 | duties guard: 'no resulta necesario responder' asks nothing (round-15 skeptic) |
| U171 | duties guard: 'no se precisa responder' asks nothing (round-15 skeptic) |
| U176 | duties guard: 'se ruega muy encarecidamente abstenerse' asks nothing - two adverbs fit the frame now (round-15 skeptic) |
| U177 | duties guard: 'se ruega encarecidamente no responder' asks nothing - an adverb cannot split the ruega-no frame (round-15 skeptic) |
| U178 | duties guard: the temper refuses only duty words - a clean six-word object still chains whole (round-15 technical control) |
| U179 | duties guard: the bare-no chain is tempered too - 'no firmes el documento envía el pago o trae' still ASKS (round-15 technical) |
| U183 | duties guard: 'se muestra el saldo' asks nothing - the announcement shape is scoped out (round-16 skeptic) |
| U184 | duties guard: 'una muestra gratuita' asks nothing - muestra the noun is scoped out (round-16 skeptic) |
| U185 | duties guard: 'se presenta el nuevo portal' asks nothing (round-16 skeptic) |
| U186 | duties guard: 'se enseña español a los niños' asks nothing - the school teaches, the reader does not (round-16 skeptic) |
| U187 | duties guard: 'muestra tu credencial' still ASKS - scoping spared the reader-directed imperative (round-16 skeptic control) |
| U188 | duties guard: a gerund inside the span stops the chain now - 'pagando la cuota o trae' still ASKS (round-16 skeptic) |
| U189 | duties guard: a glued form inside the span stops the chain - 'envíalo o trae' still ASKS (round-16 simplicity) |
| U190 | duties guard: 'no se requiere responder' asks nothing (round-16 skeptic) |
| U191 | duties guard: 'no corresponde enviar' asks nothing (round-16 skeptic) |
| U194 | duties guard: 'se ruega de manera muy encarecida abstenerse' asks nothing - the frame takes a short phrase now (round-16 skeptic) |
| U195 | duties guard: 'se presenta a la oficina mañana' ASKS again - the stamp steps aside when a place follows (round-17 skeptic) |
| U196 | duties guard: 'se presenta a trabajar' ASKS (round-17 skeptic) |
| U197 | duties guard: 'se muestra el documento al guardia' ASKS - show it to the guard is a duty (round-17 skeptic) |
| U198 | duties guard: 'se enseña el pasaporte en la puerta' ASKS (round-17 skeptic) |
| U199 | duties guard: 'se presenta el examen en el aula' asks nothing - no place or time follows the verb (round-17 skeptic control) |
| U200 | duties guard: 'trae la muestra a la oficina' still ASKS - the noun scope never shadows an imperative (round-17 skeptic control) |
| U209 | duties guard: 'se muestra la nueva tabla de tarifas' asks nothing under the guarded stamp (round-17 skeptic control) |
| U210 | duties guard: 'se enseña el pasaporte a los agentes en la puerta' ASKS - the recipient no longer pushes the gate out of reach (round-18 skeptic) |
| U211 | duties guard: 'se presenta en la oficina de recursos humanos mañana' ASKS (round-18 skeptic) |
| U212 | duties guard: 'se presenta ante el comité' ASKS - the missing shape joined the list (round-18 skeptic) |
| U213 | duties guard: 'se muestra su identificación en recepción' ASKS (round-18 skeptic) |
| U214 | duties guard: 'se muestra el documento, al guardia' ASKS - the clause span crosses the comma (round-18 technical) |
| U215 | duties guard: 'se presenta el informe anual en la sesión' asks nothing - a display place is not a destination (round-18 skeptic control) |
| U216 | duties guard: 'se ruega encarecidamente a todos los vecinos no responder' asks nothing - the frame crosses manner plus addressee now (round-18 skeptic) |
| U217 | duties guard: 'se ruega firmar el formulario y no responder' still ASKS - the temper stops the frame at the real duty (round-18 skeptic control) |
| U218 | duties guard: 'la empresa muestra sus productos' asks nothing - a named subject announcing (round-18 skeptic) |
| U219 | duties guard: 'el museo presenta una exposición' asks nothing (round-18 skeptic) |
| U220 | duties guard: 'la profesora enseña matemáticas' asks nothing (round-18 skeptic) |
| U226 | duties guard: 'el solicitante presenta los documentos' ASKS - a reader-role subject never stamps (round-19 skeptic) |
| U227 | duties guard: 'el participante presenta identificación oficial' ASKS (round-19 skeptic) |
| U228 | duties guard: 'la secretaria presenta su informe' ASKS - the English scope 'a present' no longer eats the Spanish verb (round-19 technical) |
| U229 | duties guard: 'el museo de arte presenta' asks nothing - two-word subjects stamp now (round-19 skeptic) |
| U230 | duties guard: 'el nuevo museo presenta' asks nothing - adjective before the noun (round-19 skeptic) |
| U231 | duties guard: 'la empresa familiar muestra' asks nothing - adjective after the noun (round-19 skeptic) |
| U232 | duties guard: 'se ruega no enviar documentos ni firmar el registro' asks nothing - the refrain chain crosses the object now (round-19 skeptic) |
| U233 | duties guard: 'el nuevo solicitante presenta' still ASKS - the role shield guards both subject slots (round-19 skeptic) |
| U236 | duties guard: 'el museo presenta su nueva exposición' ASKS - the tu/su shield's disclosed cost, pinned honestly (round-19 simplicity note) |
| U237 | duties guard: 'la oficina muestra el nuevo horario' asks nothing - a thing subject announcing (round-19 skeptic) |
| U239 | duties guard: 'la empresa presenta tu foto' still ASKS - the shield fires on the reader's own (round-19 judge control) |
| U240 | duties guard: 'la empleada presenta la credencial' ASKS - the role shield covers women readers now (round-20 judge) |
| U241 | duties guard: 'la candidata presenta los documentos' ASKS (round-20 judge) |
| U242 | duties guard: 'el contribuyente presenta la declaración' ASKS - tax-office role added (round-20 skeptic) |
| U243 | duties guard: 'el paciente presenta la receta' ASKS - clinic role added (round-20 skeptic) |
| U244 | duties guard: 'el titular muestra el pasaporte' ASKS (round-20 skeptic) |
| U245 | duties guard: 'un solicitante presenta documentos falsos' asks nothing - an indefinite role subject is a stranger in the news (round-20 skeptic) |
| U246 | duties guard: 'una participante presenta una demanda' asks nothing (round-20 skeptic) |
| U247 | duties guard: 'favor de no firmar, ni enviar el pago' asks nothing - a comma at the joint cannot flip a refrain into its opposite (round-20 skeptic) |
| U248 | duties guard: 'no hace falta firmar, ni enviar el formulario' asks nothing (round-20 skeptic) |
| U249 | duties guard: 'el museo, presenta una exposición' asks nothing - the comma rider (round-20 skeptic) |
| U250 | duties guard: a decomposed (NFD) Vietnamese ask still ASKS after entry normalization (round-20 technical) |
| U251 | duties guard: a decomposed (NFD) Vietnamese no-ask still asks nothing (round-20 technical) |
| U252 | duties guard: 'la vecina presenta una queja' ASKS (round-20 judge) |
| U253 | duties guard: 'un museo presenta una exposición' still asks nothing - indefinite non-role subjects still stamp (round-20 control) |
| U254 | duties guard: no text at all asks nothing - the None contract survives normalization (round-21 technical) |
| U255 | duties guard: 'los solicitantes presentan los documentos' ASKS - the scan sees plural forms now (round-21 skeptic) |
| U256 | duties guard: 'las empleadas presentan la credencial' ASKS (round-21 skeptic) |
| U257 | duties guard: 'los alumnos entregan la tarea' ASKS (round-21 skeptic) |
| U258 | duties guard: 'es importante que los solicitantes presenten los documentos' ASKS - subjunctive plural too (round-21 skeptic) |
| U259 | duties guard: 'usted presentará los documentos mañana' ASKS - future forms (round-21 skeptic) |
| U260 | duties guard: 'mañana enviarás el formulario' ASKS (round-21 skeptic) |
| U261 | duties guard: 'los museos presentan exposiciones' still asks nothing - the stamps widened in the same step (round-21 skeptic trap control) |
| U262 | duties guard: 'el museo presentará una exposición' still asks nothing - future announcement (round-21 skeptic) |
| U263 | duties guard: 'se presentan los resultados del examen' asks nothing - plural se-announcement (round-21 skeptic) |
| U264 | duties guard: 'el jubilado presenta credencial' ASKS - retiree vocabulary added (round-21 skeptic) |
| U265 | duties guard: 'la jubilada presenta credencial' ASKS (round-21 skeptic) |
| U266 | duties guard: 'el derechohabiente presenta la credencial' ASKS - clinic register added (round-21 skeptic) |
| U267 | duties guard: 'el museo de arte moderno presenta' asks nothing - the de-phrase takes a second word (round-21 skeptic) |
| U268 | duties guard: 'el titular de la cuenta presenta los documentos' ASKS - the stamp cannot re-anchor inside a role's de-phrase (round-22 skeptic) |
| U269 | duties guard: 'la titular de la tarjeta presenta la credencial' ASKS (round-22 skeptic) |
| U270 | duties guard: 'el beneficiario de la pensión presenta la credencial' ASKS (round-22 skeptic) |
| U271 | duties guard: 'la cuenta presenta un saldo de cero' still asks nothing - the thing subject still stamps (round-22 control) |
| U272 | duties guard: 'preséntenlo en la ventanilla' ASKS - glued plural imperative (round-22 skeptic) |
| U273 | duties guard: 'fírmenlo y envíenlo mañana' ASKS (round-22 skeptic) |
| U274 | duties guard: 'es posible que los datos presenten errores' asks nothing - subjunctive plurals stamp too (round-22 skeptic) |
| U275 | duties guard: 'el sistema hace que las pantallas muestren el saldo' asks nothing (round-22 skeptic) |
| U276 | duties guard: 'el becario presenta el informe' ASKS - roles round 3 (round-22 skeptic) |
| U277 | duties guard: 'la becaria presenta el informe' ASKS (round-22 skeptic) |
| U278 | duties guard: 'el pasante presenta el reporte' ASKS (round-22 skeptic) |
| U279 | duties guard: 'el arrendatario presenta el contrato' ASKS (round-22 skeptic) |
| U280 | duties guard: 'su cita es el lunes; viene a la oficina' ASKS - venir's real forms are named now (round-22 skeptic) |
| U281 | duties guard: 'usted vendrá a la oficina mañana' ASKS (round-22 judge) |
| U282 | duties guard: 'cada solicitante viene a la ventanilla' ASKS (round-22 skeptic) |
| U283 | duties guard: 'el solicitante entrega los documentos' ASKS - the generator mints singulars too (round-23 skeptic) |
| U284 | duties guard: 'el alumno entrega la tarea' ASKS (round-23 skeptic) |
| U285 | duties guard: 'el solicitante remite el pago' ASKS (round-23 skeptic) |
| U286 | duties guard: 'es necesario que el solicitante remita el pago' ASKS (round-23 skeptic) |
| U287 | duties guard: 'el titular de la cuenta de la sucursal presenta' ASKS - chained modifiers consumed (round-23 skeptic) |
| U288 | duties guard: 'el titular de la cuenta de ahorros de la sucursal presenta' ASKS (round-23 skeptic) |
| U289 | duties guard: 'el titular de la cuenta en la sucursal presenta' ASKS (round-23 skeptic) |
| U290 | duties guard: 'la cuenta del titular presenta un saldo' asks nothing - 'del' spans in the stamp (round-23 skeptic + judge) |
| U291 | duties guard: 'el museo del Prado presenta una exposición' asks nothing (round-23 judge) |
| U292 | duties guard: 'páguenlo mañana' ASKS - true imperative stems named (round-23 technical) |
| U293 | duties guard: 'tráiganlo a la oficina' ASKS (round-23 skeptic) |
| U294 | duties guard: 'los niños duermen en la sala' asks nothing - dormir struck from the named set (round-23 judge) |
| U295 | duties guard: 'el titular y la directora presentan los documentos' ASKS - coordinated subjects consumed together (round-24 skeptic) |
| U296 | duties guard: 'el solicitante y la secretaria presentan los documentos' ASKS (round-24 skeptic) |
| U297 | duties guard: 'el titular de la cuenta, junto con la directora, presenta' ASKS - the appositive is consumed too (round-24 skeptic) |
| U298 | duties guard: 'la directora y la secretaria presentan los documentos' still asks nothing - staff plus staff is a description (round-24 control) |
| U300 | duties guard: 'el titular, la directora y el gerente presentan los documentos' ASKS - a three-person list travels with the role (round-25 skeptic) |
| U301 | duties guard: 'el titular, la directora, la gerente presentan los documentos' ASKS - a bare comma list travels too (round-25 skeptic) |
| U302 | duties guard: 'el titular y la directora y la secretaria presentan los documentos' ASKS - y-conjuncts repeat (round-25 skeptic) |
| U303 | duties guard: 'el titular o la directora presenta los documentos' ASKS - the o-conjunct travels (round-25 skeptic) |
| U304 | duties guard: 'el titular junto con la directora presenta los documentos' ASKS - junto con needs no comma (round-25 skeptic) |
| U305 | duties guard: 'el titular junto a la directora presenta los documentos' ASKS - junto a travels too (round-25 skeptic) |
| U306 | duties guard: 'el titular, acompañado de la directora, presenta los documentos' ASKS - the acompañado de appositive travels (round-25 skeptic) |
| U307 | duties guard: 'ni el titular ni la directora presentan los documentos' still asks nothing - ni is a negation, never a continuation (round-25 skeptic fence) |
| U308 | duties guard: 'el titular, junto con la directora, presenta los documentos' ASKS - comma junto con without a de-phrase (round-25 skeptic) |
| U309 | duties guard: 'el titular, junto con la directora, y la gerente presentan los documentos' ASKS - a comma before the final y (round-26 skeptic) |
| U310 | duties guard: 'el titular, la directora, y el gerente presentan los documentos' ASKS - comma-y closes the list (round-26 skeptic) |
| U311 | duties guard: 'el titular y la directora, y la gerente presentan los documentos' ASKS (round-26 skeptic) |
| U312 | duties guard: 'el titular, junto con la directora, o la gerente presenta los documentos' ASKS - comma-o after an appositive (round-26 skeptic) |
| U313 | duties guard: 'el titular, así como la directora, presenta los documentos' ASKS - así como is a partner too (round-26 skeptic) |
| U314 | duties guard: 'el titular así como la directora presenta los documentos' ASKS - así como needs no commas (round-26 skeptic) |
| U315 | duties guard: 'el titular, además de la directora, presenta los documentos' ASKS - además de travels (round-26 skeptic) |
| U316 | duties guard: 'el titular acompañado de la directora presenta los documentos' ASKS - acompañado needs no commas (round-26 skeptic) |
| U317 | duties guard: 'los titulares, acompañados de las directoras, presentan los documentos' ASKS - plural acompañado (round-26 skeptic) |
| U318 | duties guard: 'las titulares, acompañadas de las directoras, presentan los documentos' ASKS - feminine plural acompañadas (round-26 skeptic) |
| U319 | duties guard: 'el titular de la cuenta y de la tarjeta presenta los documentos' ASKS - a chain link may carry the y (round-26 skeptic) |
| U320 | duties guard: 'el titular, así como la directora de la oficina, presenta los documentos' ASKS - the así como partner keeps her own chain (round-26 skeptic) |
| U321 | duties guard: 'la directora, así como la secretaria, presenta los documentos' still asks nothing - staff plus staff, así como or not (round-26 skeptic fence) |
| U322 | duties guard: 'la directora acompañada de la secretaria presenta los documentos' still asks nothing - staff pair, bare acompañado (round-26 skeptic fence) |
| U323 | duties guard: 'la cuenta de ahorros y de la tarjeta presenta un saldo' still asks nothing - a thing with two objects is an announcement (round-26 skeptic fence) |
| U324 | duties guard: 'ni el titular ni la directora, así como la gerente, presentan los documentos' still asks nothing - ni breaks the chain even with así como inside (round-26 skeptic fence) |
| U325 | duties guard: 'el titular, en la oficina, presenta los documentos' ASKS - an adjunct between subject and verb travels too (round-27 skeptic) |
| U326 | duties guard: 'el titular, según la norma, presenta los documentos' ASKS (round-27 skeptic) |
| U327 | duties guard: 'el titular, por la mañana, presenta los documentos' ASKS (round-27 skeptic) |
| U328 | duties guard: 'el titular, ante la directora, presenta los documentos' ASKS (round-27 skeptic) |
| U329 | duties guard: 'el titular, durante la reunión, presenta los documentos' ASKS (round-27 skeptic) |
| U330 | duties guard: 'el titular, con la participación de la directora, presenta los documentos' ASKS - the adjunct swallows its own de-phrase (round-27 skeptic) |
| U331 | duties guard: 'el titular por la mañana presenta los documentos' ASKS - a bare adjunct travels on the chain (round-27 skeptic) |
| U332 | duties guard: 'el titular según la norma presenta los documentos' ASKS - bare según (round-27 skeptic) |
| U333 | duties guard: 'el titular con la directora presenta los documentos' ASKS - bare con adjunct (round-27 skeptic) |
| U334 | duties guard: 'tanto el titular como la directora presentan los documentos' ASKS - tanto...como (round-27 skeptic) |
| U335 | duties guard: 'el titular como la directora presentan los documentos' ASKS - bare como (round-27 skeptic) |
| U336 | duties guard: 'el titular, como la directora, presenta los documentos' ASKS - appositive como (round-27 skeptic) |
| U337 | duties guard: 'el titular y/o la directora presentan los documentos' ASKS - the written y/o (round-27 skeptic) |
| U338 | duties guard: 'el titular y también la directora presentan los documentos' ASKS - the también slot (round-27 skeptic) |
| U339 | duties guard: 'el titular, así como también la directora, presenta los documentos' ASKS - así como también (round-27 skeptic) |
| U340 | duties guard: 'el titular, asi como la directora, presenta los documentos' ASKS - senders drop the accent (round-27 skeptic) |
| U341 | duties guard: 'el titular, ademas de la directora, presenta los documentos' ASKS - accent dropped (round-27 skeptic) |
| U342 | duties guard: 'el titular, acompanado de la directora, presenta los documentos' ASKS - accents dropped (round-27 skeptic) |
| U343 | duties guard: 'la directora, en la oficina, presenta los documentos' still asks nothing - a staff adjunct is a description (round-27 skeptic fence) |
| U344 | duties guard: 'el museo, en la plaza, presenta una exposición' still asks nothing - a thing adjunct is an announcement (round-27 skeptic fence) |
| U345 | duties guard: 'la cuenta, como la tarjeta, presenta un saldo' still asks nothing - thing plus como (round-27 skeptic fence) |
| U346 | duties guard: 'tanto la directora como la secretaria presentan los documentos' still asks nothing - staff tanto...como (round-27 skeptic fence) |
| U347 | duties guard: 'ni el titular ni la directora, en la oficina, presentan los documentos' still asks nothing - the ni pair survives an adjunct (round-27 skeptic fence) |
| U348 | duties guard: 'la directora, asi como la secretaria, presenta los documentos' still asks nothing - staff pair, accent dropped (round-27 skeptic fence) |
| U349 | duties guard: 'el titular, de la cuenta, presenta los documentos' ASKS - a parenthetical de-phrase travels too (round-28 technical) |
| U350 | duties guard: 'el titular, como la directora, de la cuenta, presenta los documentos' ASKS - member then parenthetical (round-28 technical) |
| U351 | duties guard: 'el titular, mediante la presente, presenta los documentos' ASKS - the formal letter's stock adjunct (round-28 skeptic) |
| U352 | duties guard: 'el titular mediante la presente presenta los documentos' ASKS - bare mediante on the chain (round-28 skeptic) |
| U353 | duties guard: 'el titular, a través de la sucursal, presenta los documentos' ASKS (round-28 skeptic) |
| U354 | duties guard: 'el titular a través de la plataforma presenta los documentos' ASKS - bare a través de (round-28 skeptic) |
| U355 | duties guard: 'el titular, por medio de la presente, presenta la solicitud' ASKS - the multiword unit sits in the member (round-28 skeptic) |
| U356 | duties guard: 'el beneficiario, de parte de la familia, presenta la solicitud' ASKS (round-28 skeptic) |
| U357 | duties guard: 'el titular, desde la aplicación, presenta los documentos' ASKS (round-28 skeptic) |
| U358 | duties guard: 'el titular desde el portal presenta los documentos' ASKS - bare desde (round-28 skeptic) |
| U359 | duties guard: 'el titular, para la renovación, presenta los documentos' ASKS - para in the member only (round-28 skeptic) |
| U360 | duties guard: 'el titular, para presentar los documentos, acude a la ventanilla' still ASKS - para never joins the chain, so the purpose infinitive still reaches the scan (round-28 skeptic control) |
| U361 | duties guard: 'la directora, mediante la presente, presenta los documentos' still asks nothing - staff stock adjunct (round-28 skeptic fence) |
| U362 | duties guard: 'la directora, de la oficina, presenta los documentos' still asks nothing - a staff parenthetical is a description (round-28 technical fence) |
| U363 | duties guard: 'el museo, desde la plaza, presenta una exposición' still asks nothing - thing plus desde (round-28 skeptic fence) |
| U364 | duties guard: 'la cuenta, a través de la sucursal, presenta un saldo' still asks nothing - thing plus a través de (round-28 skeptic fence) |
| U365 | duties guard: 'ni el titular ni la directora, mediante la presente, presentan los documentos' still asks nothing - the ni pair survives the new adjuncts (round-28 skeptic fence) |
| U366 | duties guard: 'la directora, para la renovación, presenta los documentos' still asks nothing - staff para (round-28 skeptic fence) |
| U367 | duties guard: 'el titular, a nombre de la empresa, presenta los documentos' ASKS - the one-letter preposition opens the phrase (round-29 skeptic) |
| U368 | duties guard: 'el titular, a petición de la institución, presenta los documentos' ASKS (round-29 skeptic) |
| U369 | duties guard: 'el titular, en atención a la solicitud, presenta los documentos' ASKS - the phrase ENDS in the missing link (round-29 skeptic) |
| U370 | duties guard: 'el titular, en cuanto a la solicitud, presenta los documentos' ASKS - a top-frequency connector (round-29 skeptic) |
| U371 | duties guard: 'el titular a la ventanilla presenta los documentos' ASKS - bare a plus determiner (round-29 skeptic) |
| U372 | duties guard: 'el titular, para efectos de la presente, presenta los documentos' ASKS - the unit sits in the member only, para still out of the chain (round-29 skeptic) |
| U373 | duties guard: 'el titular, al amparo de la norma, presenta los documentos' ASKS - al is a contraction no chain link matches (round-29 skeptic) |
| U374 | duties guard: 'el titular, de la cuenta a la sucursal, presenta los documentos' ASKS - the a-link exercised INSIDE the comma-led member's span (round-29 member-side pin) |
| U375 | duties guard: 'el titular, a la oficina de la sucursal, presenta los documentos' ASKS - the comma-led member's own link IS the a-link (round-29 member-side pin) |
| U376 | duties guard: 'el museo, en su sala, presenta una exposición' asks NOTHING - a possessive intervener no longer invents a duty (round-29 judge) |
| U377 | duties guard: 'el banco, desde su portal, presenta la nueva aplicación' asks NOTHING (round-29 judge) |
| U378 | duties guard: 'la cuenta, en su estado, presenta un saldo de cero' asks NOTHING (round-29 judge) |
| U379 | duties guard: 'la secretaria, en su oficina, presenta los documentos' asks NOTHING - the secretaria doctrine holds in the su shape (round-29 judge) |
| U380 | duties guard: 'el museo, hoy, presenta una exposición' asks NOTHING - a bare time word between subject and verb (round-29 judge) |
| U381 | duties guard: 'el titular, en su oficina, presenta los documentos' still ASKS - the stamp's new segment carries the role guard, so a role subject keeps its duty (round-29 judge control) |
| U382 | duties guard: 'el titular va a presentar los documentos' still ASKS - the a-periphrase is untouched; a heads infinitives only after a verb (round-29 skeptic control) |
| U383 | duties guard: 'la directora, a nombre de la empresa, presenta los documentos' still asks nothing - staff a-opener (round-29 skeptic fence) |
| U384 | duties guard: 'el museo, en cuanto a la exposición, presenta una muestra' still asks nothing - thing plus a-tail (round-29 skeptic fence) |
| U385 | duties guard: 'ni el titular ni la directora, a nombre de la empresa, presentan los documentos' still asks nothing - the ni pair survives an a-opener (round-29 skeptic fence) |
| U386 | duties guard: 'la directora, para efectos de la presente, presenta los documentos' still asks nothing - staff member-only unit (round-29 skeptic fence) |
| U387 | duties guard: 'su estado de cuenta presenta un saldo de cero' asks NOTHING - a possessive head is an announcement, the bank's commonest frame (round-30 skeptic) |
| U388 | duties guard: 'su estado de cuenta muestra un saldo de cero' asks NOTHING (round-30 skeptic) |
| U389 | duties guard: 'su representante presenta los documentos' asks NOTHING - a third person acting is news, as staff announcements are (round-30 skeptic) |
| U390 | duties guard: 'su estado de cuenta, en su portal, muestra un saldo de cero' asks NOTHING - possessive head plus the intervener segment (round-30 skeptic) |
| U391 | duties guard: 'su titular presenta los documentos' still ASKS - the possessive head carries the role guard (round-30 skeptic fence) |
| U392 | duties guard: 'su cuenta muestra su saldo' still ASKS - the verb-adjacent su refusal is untouched (round-30 skeptic fence) |
| U393 | duties guard: 'el titular recoge la carpeta y presenta los documentos' ASKS - no fake subject from the object plus y (round-30 skeptic) |
| U394 | duties guard: 'el titular recoge la carpeta y muestra los documentos' ASKS (round-30 skeptic) |
| U395 | duties guard: 'el paciente recoge la tarjeta y presenta los documentos' ASKS (round-30 skeptic) |
| U396 | duties guard: 'el titular va a la oficina y presenta los documentos' ASKS - the object slot takes a plus determiner (round-30 skeptic) |
| U397 | duties guard: 'el museo exhibe la colección y presenta una muestra' still asks nothing - the same swallow is load-bearing here and was NOT guarded away (round-30 skeptic fence) |
| U398 | duties guard: 'la secretaria recoge la carpeta y presenta los documentos' still asks nothing - the staff twin keeps the doctrine (round-30 skeptic fence) |
| U399 | duties guard: 'el museo, en atención a la muestra, presenta una exposición' asks NOTHING - the scope no longer starves the stamp of its anchor (round-30 judge) |
| U400 | duties guard: 'el museo, en la muestra, presenta una exposición' asks NOTHING (round-30 judge) |
| U401 | duties guard: 'el titular, en atención a la muestra, presenta los documentos' still ASKS - the role twin keeps its duty (round-30 judge control) |
| U402 | duties guard: 'el titular envía el pago y archiva los documentos' ASKS - the tempered segment no longer eats a duty first verb (round-31 judge) |
| U403 | duties guard: 'el titular firma el contrato y guarda la copia' ASKS (round-31 judge) |
| U404 | duties guard: 'el paciente entrega la tarjeta y espera en la sala' ASKS (round-31 judge) |
| U405 | duties guard: 'el titular envía el pago y la directora archiva los documentos' ASKS - a new clause after the y is not the segment's cell (round-31 judge) |
| U406 | duties guard: 'su titular, en su portal, presenta los documentos' ASKS - the stamp no longer re-anchors on the intervener's noun (round-31 technical) |
| U407 | duties guard: 'su paciente, en su sala, presenta los documentos' ASKS (round-31 technical) |
| U408 | duties guard: 'la galería, con la muestra gratuita, presenta una exposición' asks NOTHING - the refusal sees past gratuita (round-31 technical) |
| U409 | duties guard: 'la muestra gratuita presenta los resultados' asks NOTHING (round-31 technical) |
| U411 | round trip: a Spanish email is detected as Spanish |
| U415 | round trip: with no model configured, translate_reply refuses cleanly instead of guessing |
| U416 | duties guard: 'el titular, junto a la directora, recoge la carpeta y presenta los documentos' ASKS - the segment crosses the closing comma (round-33) |
| U417 | duties guard: 'el titular, en su oficina, recoge la carpeta y presenta los documentos' ASKS (round-33) |
| U418 | duties guard: 'el paciente, acompañado de su esposa, recoge la tarjeta y presenta los documentos' ASKS (round-33) |
| U419 | duties guard: 'el titular, de la cuenta, recoge la carpeta y presenta los documentos' ASKS (round-33) |
| U420 | duties guard: 'el titular de la cuenta, en su oficina, recoge la carpeta y presenta los documentos' ASKS - chain plus parenthetical compound (round-33) |
| U421 | duties guard: 'el titular, junto a su esposa, recoge la carpeta y presenta los documentos' ASKS - the parenthetical members take the possessive (round-33) |
| U422 | duties guard: 'el paciente, acompañado de su esposa, presenta los documentos' ASKS - single verb, the stamp can no longer anchor on the parenthetical's su (round-33) |
| U423 | duties guard: 'el titular, junto a su esposa, presenta los documentos' ASKS (round-33) |
| U424 | duties guard: 'el titular en su oficina recoge la carpeta y presenta los documentos' ASKS - the chain links take the possessive in both spellings (round-33) |
| U425 | labeled dates ES: the Maria sample carries Spanish labels (Fecha original de la reunión / Nueva fecha de la reunión / Responder antes del) on the same values |
| L03 | api: dateless -> empty list |

## Every test — Vietnamese (22)

| ID | What it checks |
|---|---|
| U89 | duties guard: formal Vietnamese 'chuyển khoản' (transfer the money) is a real ask (round-7 skeptic) |
| U90 | duties guard: formal Vietnamese 'nộp' (submit) is a real ask (round-7 skeptic) |
| U100 | duties guard: Vietnamese 'phản hồi' (respond) is a real ask (round-8 skeptic) |
| U117 | duties guard: Vietnamese 'không cần nộp' asks nothing - the governed lift Spanish and English already had (round-10 skeptic) |
| U118 | duties guard: Vietnamese 'không cần phải nộp' asks nothing (round-10 skeptic) |
| U126 | duties guard: Vietnamese 'đừng trả lời' asks nothing - the negative imperative has a lift now (round-11 skeptic) |
| U131 | duties guard: 'đừng quên nộp' still ASKS - don't-forget is a real duty in Vietnamese too (round-11 skeptic control) |
| U138 | duties guard: Vietnamese 'không nên trả lời' asks nothing - the should-not modal (round-12 skeptic) |
| U139 | duties guard: Vietnamese 'chớ trả lời' asks nothing - the literary don't (round-12 skeptic) |
| U140 | duties guard: the Vietnamese no-need lift governs its 'hay' chain too - 'không cần phải nộp hồ sơ hay trả lời' asks nothing (round-12 skeptic) |
| U149 | duties guard: Vietnamese 'không phải nộp' asks nothing - it-is-not-that-you-must (round-13 skeptic) |
| U150 | duties guard: 'đừng có trả lời' asks nothing - the có particle cannot shield the verb (round-13 skeptic) |
| U158 | duties guard: Vietnamese 'không cần thiết phải nộp' asks nothing - the frame carries thiết (round-14 skeptic) |
| U168 | duties guard: Vietnamese 'hãy mang thẻ' ASKS - bring is a duty verb now (round-15 skeptic) |
| U174 | duties guard: Vietnamese 'không nhất thiết phải trả lời' asks nothing (round-15 skeptic) |
| U175 | duties guard: Vietnamese 'không bắt buộc phải nộp' asks nothing (round-15 skeptic) |
| U193 | duties guard: Vietnamese 'không việc gì phải trả lời' asks nothing (round-16 skeptic) |
| U235 | duties guard: Vietnamese 'không cần trả lời' asks nothing under the bounded stamps (round-19 technical control) |
| U412 | round trip: a Vietnamese email is detected as Vietnamese |
| U426 | labeled dates VI: the Maria sample carries Vietnamese labels (Ngày họp ban đầu / Ngày họp mới / Trả lời trước) on the same values |
| L04 | api: Spanish date + lang es |
| L05 | api: Vietnamese date + lang vi |

## Every test — English (55)

| ID | What it checks |
|---|---|
| U70 | facts guard: date-label rows and bare weekdays can NEVER stand as facts |
| U71 | duties guard: a no-ask sentence can NOT erase a real ask in the next one (skeptic P10) |
| U73 | duties guard: a question mark alone is conversation, not a duty (skeptic P9) |
| U74 | duties guard: the noun 'deadline' alone asks nothing (skeptic P6) |
| U76 | duties guard: Spanish imperative 'responde' is a real ask even under the English picker (round-4 skeptic) |
| U84 | duties guard: formal English 'kindly requested to remit' is a real ask (round-6 skeptic) |
| U85 | memory: a torn main file falls back to the .bak - follow-ups survive a crash (round-6 technical) |
| U91 | duties guard: passive 'must be signed and returned by Friday' is a real ask (round-7 skeptic) |
| U98 | duties guard: passive 'must be paid by Friday' is a real ask (round-8 skeptic) |
| U99 | duties guard: passive 'must be sent to our office by Friday' is a real ask (round-8 skeptic) |
| U101 | duties guard: the standard 'Do not reply' footer asks NOTHING (round-8 skeptic) |
| U102 | duties guard: 'don't need to reply' asks nothing (round-8 skeptic) |
| U105 | duties guard: a curly apostrophe (phones type it) cannot defeat 'don't need to' (round-9 technical note) |
| U110 | duties guard: 'don't have to sign' asks nothing (round-9 skeptic) |
| U113 | duties guard: 'would you mind sending' is a real ask (round-9 skeptic) |
| U119 | duties guard: 'you needn't sign' asks nothing (round-10 skeptic) |
| U125 | duties guard: a general 'do not send' asks nothing - not just 'do not reply' (round-11 skeptic) |
| U127 | duties guard: the stamp 'for information only - no reply expected' asks nothing (round-11 skeptic) |
| U130 | duties guard: 'do not forget to sign' still ASKS - the do-not lift cancels only its own verb (round-11 skeptic control) |
| U136 | duties guard: 'never reply' asks nothing - negation by adverb (round-12 skeptic) |
| U137 | duties guard: 'we ask that you not reply' asks nothing - the negation sits between you and the verb (round-12 skeptic) |
| U147 | duties guard: 'you need not reply' asks nothing - 'need not' beside 'needn't' (round-13 skeptic) |
| U148 | duties guard: the stamp 'no reply is necessary' asks nothing (round-13 skeptic) |
| U159 | duties guard: 'you are not required to sign' asks nothing - the governed not-required lift (round-14 skeptic) |
| U172 | duties guard: 'it is not necessary to sign' asks nothing (round-15 skeptic) |
| U173 | duties guard: 'you have no obligation to sign' asks nothing (round-15 skeptic) |
| U180 | duties guard: 'show your phone at the door' ASKS - English learned the physical verbs too (round-16 reader) |
| U181 | duties guard: 'present your ID' ASKS (round-16 reader) |
| U182 | duties guard: 'come to the office' ASKS (round-16 reader) |
| U192 | duties guard: 'you are not obliged to sign' asks nothing (round-16 skeptic) |
| U201 | duties guard: 'your present address is on file' asks nothing - present the adjective is scoped (round-17 technical) |
| U202 | duties guard: 'at present, the office is closed' asks nothing (round-17 technical) |
| U203 | duties guard: 'the present policy stays in effect' asks nothing (round-17 technical) |
| U204 | duties guard: 'the show starts at eight' asks nothing - show the noun is scoped (round-17 technical) |
| U205 | duties guard: 'come Friday, the office closes early' asks nothing - the idiom is scoped (round-17 technical) |
| U206 | duties guard: 'come rain or shine, the picnic is on' asks nothing (round-17 technical) |
| U207 | duties guard: 'good news will come' ASKS again - 'will come' was dropped in round 18 because it also ate 'you will come' orders; the third-person invention is the accepted cheaper direction (round-18 technical) |
| U208 | duties guard: 'please show the letter to the guard' still ASKS - scoping spared the imperative (round-17 technical control) |
| U221 | duties guard: 'present address proof at the counter' ASKS again - the scope carries 'your' now (round-18 technical) |
| U222 | duties guard: 'you will come to the office tomorrow' ASKS again (round-18 technical) |
| U223 | duties guard: 'this gift is a present' asks nothing (round-18 skeptic) |
| U224 | duties guard: 'come spring, the garden opens' asks nothing (round-18 skeptic) |
| U225 | duties guard: 'show times are posted at the door' asks nothing (round-18 skeptic) |
| U234 | duties guard: 'show the present policy to new hires' still ASKS - boundaries kept the scope, the verb survives (round-19 technical control) |
| U238 | duties guard: 'come winter, the office closes early' asks nothing under the bounded stamps (round-19 control) |
| U299 | duties guard: 'the summary is on page 3 of the annual report' asks nothing - the false Spanish mint 'page' is struck (round-24 technical) |
| L16 | followups: cleared email appears by mid; NO address field is published |
| L20 | bulk: empty inbox landing shows the empty note (no button to press) |
| L24 | bulk: combined list aggregates actions from all 3 emails |
| L25 | bulk: the inbox itself is untouched (nothing deleted, nothing sent) |
| L28 | sample button fills the form (Maria + Room 4) |
| L29 | paste: HTML is escaped, never rendered |
| L35 | reply: draft page first - textarea + Send button, NOTHING sent |
| L36 | reply send: sent page + both-emails button + edited words delivered |
| L37 | reply gate: a wrong address is refused, nothing sent |

## Every test — all languages / structure (114)

| ID | What it checks |
|---|---|
| U01 | weekday month day |
| U02 | moved-from pair, in order, nothing else |
| U03 | reply-before date |
| U04 | US slash date |
| U05 | ISO date |
| U06 | ordinal + 24h time |
| U07 | month day, year |
| U08 | US dash date |
| U09 | AM/PM one token; single-digit room skipped |
| U10 | midnight AM |
| U11 | bare time |
| U12 | impossible date copied verbatim (rules never validate) |
| U13 | the real sample email |
| U14 | same date twice -> once (dedupe) |
| U15 | money with cents |
| U16 | single-digit money counts |
| U17 | room + people |
| U18 | decimal hours |
| U19 | comma-grouped people |
| U20 | money then people, source order |
| U21 | bare year is a plain number |
| U22 | single digits only -> nothing |
| U23 | cap of 6, dates first |
| U24 | two prices, exactly as written |
| U25 | phone number never extracted |
| U26 | a range is not a date |
| U27 | a fraction is not a slash date |
| U28 | day inside a date is not listed twice |
| U29 | ISO vs bare year separated by spans |
| U30 | dash fragment rejected |
| U31 | day-first form: only the number, no invented date |
| U32 | long digit run is a number |
| U33 | dateless hello -> nothing |
| U34 | empty input -> no dates, no actions (nothing invented) |
| U35 | no subject -> what falls back to the sentence |
| U36 | 'tomorrow' is never turned into a date |
| U37 | relative weekday is not a date |
| U38 | no sender -> Unknown sender |
| U39 | es weekday date |
| U40 | es full date with year |
| U41 | es time with p. m. |
| U42 | es date, no English phantom |
| U43 | es dateless |
| U44 | es facts keys + es steps |
| U45 | vi date |
| U46 | vi full date with year |
| U47 | vi word time |
| U48 | vi colon time |
| U49 | vi dateless |
| U50 | invented $999 / January 40 / 41 / 9:99 cut; real kept |
| U51 | grounded $25 kept, invented $26 cut |
| U52 | real 2-digit-day date keeps its day; invented date cut |
| U53 | a sentence with no tokens passes unchanged |
| U54 | empty allowed set -> no digits survive |
| U55 | ordinal normalized in allowed tokens |
| U56 | $ and comma normalized in allowed tokens |
| U57 | es: real date keeps its day; invented es date cut |
| U58 | max 3 actions at rules level |
| U59 | no hints -> fallback action + fixed steps |
| U60 | unsupported lang falls back to English, no crash |
| U61 | dotted month date extracted: 'Jan. 5' lands in the box |
| U62 | dotted date grounded: real 'Jan. 5' kept, invented 'Jan. 9' cut |
| U63 | fact KEYS grounded: 'January 40' stripped from a key |
| U64 | junk fact rows dropped, anchored rows kept |
| U65 | duties guard: a no-ask email gets the honest line, not invented duties |
| U66 | duties guard stays silent when the email asks |
| U67 | labeled dates: the sample reads exactly as Jose Luis wrote it |
| U68 | labeled dates: pay-by takes its label from the email's own verb |
| U69 | labeled dates: no cue words -> NO label is invented |
| U410 | round trip: the Maria sample email is detected as written in English |
| U413 | round trip: a translation that copies the date and time word-for-word passes the dates check |
| U414 | round trip: a translation that REFORMATS the date fails the dates check - it would never be sent |
| U427 | labeled dates: VALUES byte-identical in en/es/vi, and the same rows are labeled in all three |
| U428 | labeled dates: pay-by in ES (Pagar antes del) + VI (Trả tiền trước) |
| U429 | labeled dates: send-by in ES (Enviar antes del) + VI (Gửi trước) |
| U430 | labeled dates: original date (no meeting) in ES (Fecha original) + VI (Ngày ban đầu) |
| U431 | labeled dates: new date (no meeting) in ES (Nueva fecha) + VI (Ngày mới) |
| U432 | labeled dates: no cue words -> NO label in ES or VI either |
| U433 | labeled dates: an email written in Spanish/Vietnamese gets no label its cues do not earn |
| U434 | labeled dates: G06's impossible date copied verbatim, unlabeled, in ES + VI (copies, never validates) |
| U435 | labeled dates: transform() - the function /api/clear serves - carries the localized labels |
| U436 | mobile overflow: the .box container carries overflow-wrap:anywhere |
| U437 | mobile overflow: the .card container carries overflow-wrap:anywhere |
| U438 | mobile overflow: the found-address box is a .box and carries the address inside it |
| U439 | mobile overflow: the clear page source line carries its own overflow-wrap |
| U440 | mobile overflow: no global break-all in the CSS (the forbidden fix stays out) |
| L15 | followups: empty store -> count 0, empty list |
| L18 | followups: Content-Type is JSON |
| L17 | followups: sending the reply closes the follow-up |
| L01 | api: the sample email, exact 4 dates |
| L02 | api: slash date |
| L06 | api: no sender/subject -> Unknown sender, all keys present |
| L07 | api: numbers in text order |
| L08 | api: phone + range guards hold |
| L09 | api: no text field -> 400 JSON error |
| L10 | api: empty text -> 400 |
| L11 | api: non-JSON body -> 400, never a stack page |
| L12 | api: 60,000 chars -> 4xx, no clear page |
| L13 | api: GET on the POST door -> 404 |
| L14 | api: unknown lang -> English fallback |
| L19 | bulk: empty inbox -> 200, 0 cleared, no crash |
| L21 | bulk slim: 1 email -> exactly 1 line naming Maria + subject + her NEW meeting date WITH its label + the tap-to-open link |
| L22 | bulk slim: behind the tap, Maria's full clear page with her labeled dates |
| L23 | bulk slim: 3 emails -> 3 lines, each with ONLY its own date (Maria's line carries her NEW date, labeled) |
| L26 | bulk slim: a second press shows the same line count (idempotent) |
| L27 | home: one Read-my-story button + the hero |
| L30 | paste: 60,000 chars -> polite too-long refusal |
| L31 | why page: research markers |
| L32 | connected: page shape only (LIVE/DOWN is the provider's, not asserted) |
| L33 | followups: clean state shows the empty marker |
| L34 | proxy: a write through the public Mailpit door -> 403, inbox intact |
| L38 | reply paste: unmatched sender -> NO SEND BUTTON, no send form |
| L39 | reply paste: blank/blank adopts Maria - her address + a send form |
| L40 | reply: GET on the send door -> 404, nothing sent |

## How to run them

| Suite | Command |
|---|---|
| Unit scenarios | `python3 tests/scenarios.py unit` |
| Live scenarios | `python3 tests/scenarios.py live` (against the demo inside the Sprite) |
| Smoke | `python3 tests/smoke_test.py` |
| Playwright | `npx tsx tests/playwright-test.ts` (inside the Sprite) |
| Garbage battery | The 14 inputs above, run through `clearday._has_ask` and `clearday.transform` — outputs recorded in this file. |


## Live-suite correction (Nov 28)

The live half of this catalog (L01–L40) carries a correction. As committed
through round 33, `tests/scenarios.py` used `re.search` in check L22 but
never imported `re` — every live run stopped at L22, and L22–L40 had never
executed. The stress crew found it (Nov 28) by running the suites until they
broke. Fixes, all in the test file or one restored line of page copy:

- `import re` added; the test reset and L33's setup now remove
  `memory.json.bak` as well as `memory.json` (the app restores follow-ups
  from the backup after a crash — pinned behavior, U85 — so a reset that
  leaves the backup is not a reset).
- L32 caught the /connected page missing its "No typed-in numbers" note —
  the words were in the string table but rendered nowhere. Restored in
  `render.py`.

First complete verdict, Nov 28, final build: **40 of 40 live checks PASS**,
executed as the suite's own statements in four sequential chunks (the
single-process run repeatedly wedged in the harness's retry stacks against
the test inbox). The unit half needs no such note: 440 of 440, and the
stress crew ran the earlier 424-check suite 100 times with zero differences.
