# Materiali di Vanda per le ADS

Packshot, font e modello per comporre le creatività Meta di Vanda con Claude.
Repository **pubblico**: qui entra solo ciò che è già pubblico (prodotti in vendita, loghi, modelli). Niente prodotti non ancora usciti, documenti interni, numeri o dati di clienti.

## Regola che non si discute

Il prodotto entra **solo** come immagine originale, presa dalla cartella `prodotti/`. Non si genera, non si ridisegna, non si «migliora» con un'AI, nemmeno se sembra più bello. Un'AI che ridisegna la scatola cambia il marchio e le scritte dell'etichetta: è già successo.

La creatività si fa solo con `componi.py`, che ritaglia e ridimensiona il packshot senza toccarlo.

## Istruzioni per Claude

1. Scarica questo repository. Se `git` c'è: `git clone https://github.com/pierdante/vanda-materiali.git`. Se no, scarica lo zip `https://github.com/pierdante/vanda-materiali/archive/refs/heads/main.zip` e scompattalo.
2. Se manca Pillow: `pip install pillow`.
3. Componi:
   ```
   python componi.py --prodotto prodotti/esperivit-q100/frontale.png \
     --titolo "..." --sottotitolo "..." --invito "..." --formato 4x5 --out ads.png
   ```
   Formati: `4x5` (1080×1350, feed), `9x16` (1080×1920, storie e reel), `1x1` (1080×1080).
4. Mostra l'immagine e consegnala come file.

Se non riesci a scaricare il repository, **fermati e dillo**: non ricostruire il prodotto in altro modo.

## Testi

- Titolo breve, al massimo due righe. Invito: una riga.
- Lo script va a capo da solo. Per scegliere tu dove andare a capo, metti `|` nel punto giusto: `--titolo "Tre confezioni, | ne paghi due"`. Va a capo dove la frase fa una pausa naturale, di solito dopo la virgola.
- Claim di meccanismo sì (come agisce, cosa contiene). Claim di esito mai: niente «previene», «riduce», «protegge da», «abbassa il rischio».
- Fatti di prodotto, formulazioni approvate e claim vengono dal Cervellone di Vanda. Se non lo hai collegato, scrivi solo nome, formato e offerta, e dillo.

## Prodotti disponibili

| Prodotto | File |
|---|---|
| Esperivit Q100, confezione frontale | `prodotti/esperivit-q100/frontale.png` |

## Font

Inter, © The Inter Project Authors, licenza SIL Open Font License 1.1 (`font/OFL.txt`).
Immagini dei prodotti © Vanda Farmaceutici: non riutilizzarle fuori dalle comunicazioni di Vanda.
