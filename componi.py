"""Compone una creativita Meta di Vanda dal packshot VERO, senza ridisegnarlo.

Il prodotto si prende solo dalla cartella prodotti/ di questo repository:
viene ritagliato ai bordi trasparenti e ridimensionato, mai generato o modificato.

Uso:
    python componi.py --prodotto prodotti/esperivit-q100/frontale.png \
        --titolo "..." --sottotitolo "..." --invito "..." --formato 4x5 --out ads.png

Formati: 4x5 (1080x1350, feed), 9x16 (1080x1920, storie e reel), 1x1 (1080x1080).
Richiede Pillow (pip install pillow).
"""
import argparse
import os
import sys

try:
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
except ImportError:
    sys.exit("Manca Pillow: esegui  pip install pillow  e riprova.")

QUI = os.path.dirname(os.path.abspath(__file__))
FONT = {
    "bold": os.path.join(QUI, "font", "Inter-Bold.otf"),
    "regular": os.path.join(QUI, "font", "Inter-Regular.otf"),
    "semibold": os.path.join(QUI, "font", "Inter-SemiBold.otf"),
}
FORMATI = {"4x5": (1080, 1350), "9x16": (1080, 1920), "1x1": (1080, 1080)}

# Colori di prova, presi dalla scatola di Esperivit Q100
SCURO = (43, 43, 43)
ARANCIO = (224, 90, 43)
GIALLO = (232, 176, 48)
CREMA = (250, 246, 238)


def gradiente(w, h, c1, c2):
    g = Image.new("RGB", (w, h), c1)
    d = ImageDraw.Draw(g)
    for x in range(w):
        t = x / max(1, w - 1)
        d.line([(x, 0), (x, h)], fill=tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3)))
    return g


def a_capo(d, testo, font, larghezza):
    """Va a capo da sola, ma rispetta gli a capo scritti a mano: «|» o «\\n»."""
    testo = testo.replace("\\n", "\n").replace("|", "\n")
    righe = []
    for blocco in testo.split("\n"):
        riga = ""
        for parola in blocco.split(" "):  # solo spazi normali: lo spazio inseparabile tiene unite le parole
            if not parola:
                continue
            prova = (riga + " " + parola).strip()
            if d.textlength(prova, font=font) <= larghezza:
                riga = prova
            else:
                if riga:
                    righe.append(riga)
                riga = parola
        if riga:
            righe.append(riga)
    return righe


def prodotto_ammesso(percorso):
    """Il prodotto deve stare dentro prodotti/ di questo repository."""
    reale = os.path.realpath(os.path.join(QUI, percorso) if not os.path.isabs(percorso) else percorso)
    radice = os.path.realpath(os.path.join(QUI, "prodotti"))
    return reale if reale.startswith(radice + os.sep) and os.path.isfile(reale) else None


def componi(prodotto, titolo, sottotitolo, invito, formato, out):
    W, H = FORMATI[formato]
    # nelle storie l'interfaccia copre circa il 14% in alto e in basso
    alto = int(H * 0.14) if formato == "9x16" else 0
    basso = int(H * 0.14) if formato == "9x16" else 0

    tela = Image.new("RGB", (W, H), CREMA)
    d = ImageDraw.Draw(tela)
    m = int(W * 0.08)
    y = m + alto

    f_titolo = ImageFont.truetype(FONT["bold"], int(W * 0.078))
    for r in a_capo(d, titolo, f_titolo, W - 2 * m):
        d.text((m, y), r, font=f_titolo, fill=SCURO)
        y += int(f_titolo.size * 1.15)
    if sottotitolo:
        y += int(W * 0.02)
        f_sotto = ImageFont.truetype(FONT["regular"], int(W * 0.040))
        for r in a_capo(d, sottotitolo, f_sotto, W - 2 * m):
            d.text((m, y), r, font=f_sotto, fill=SCURO)
            y += int(f_sotto.size * 1.35)

    banda_h = int(H * 0.10) if formato == "9x16" else int(H * 0.14)
    banda_y = H - banda_h - basso
    tela.paste(gradiente(W, H - banda_y, ARANCIO, GIALLO), (0, banda_y))
    f_invito = ImageFont.truetype(FONT["semibold"], int(W * 0.045))
    righe_invito = a_capo(d, invito, f_invito, W - 2 * m)[:2]
    alt_invito = len(righe_invito) * int(f_invito.size * 1.2)
    yi = banda_y + (banda_h - alt_invito) / 2
    for r in righe_invito:
        tw = d.textlength(r, font=f_invito)
        d.text(((W - tw) / 2, yi), r, font=f_invito, fill=(255, 255, 255))
        yi += int(f_invito.size * 1.2)

    pk = Image.open(prodotto).convert("RGBA")
    box = pk.getbbox()
    if box:
        pk = pk.crop(box)  # solo i bordi trasparenti, il prodotto resta intatto
    spazio_h = banda_y - y - int(H * 0.05)
    s = min((W - 2 * m) / pk.width, spazio_h / pk.height)
    pk = pk.resize((max(1, int(pk.width * s)), max(1, int(pk.height * s))), Image.LANCZOS)
    px = (W - pk.width) // 2
    py = y + (banda_y - y - pk.height) // 2
    ombra = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    nera = Image.new("RGBA", pk.size, (0, 0, 0, 255))
    nera.putalpha(pk.split()[3].point(lambda v: int(v * 0.28)))
    ombra.paste(nera, (px + int(W * 0.012), py + int(W * 0.022)), nera)
    ombra = ombra.filter(ImageFilter.GaussianBlur(W * 0.015))
    tela = Image.alpha_composite(tela.convert("RGBA"), ombra)
    tela.alpha_composite(pk, (px, py))
    tela.convert("RGB").save(out, quality=95)
    return out, (W, H)


def main():
    p = argparse.ArgumentParser(description="Creativita Meta di Vanda dal packshot vero")
    p.add_argument("--prodotto", required=True, help="file dentro prodotti/, per esempio prodotti/esperivit-q100/frontale.png")
    p.add_argument("--titolo", required=True)
    p.add_argument("--sottotitolo", default="")
    p.add_argument("--invito", required=True, help="testo della fascia in basso")
    p.add_argument("--formato", choices=FORMATI.keys(), default="4x5")
    p.add_argument("--out", default="creativita.png")
    a = p.parse_args()

    prodotto = prodotto_ammesso(a.prodotto)
    if not prodotto:
        sys.exit("Prodotto non ammesso: usa solo un file della cartella prodotti/ di questo repository. "
                 "Il prodotto non si genera e non si ridisegna.")
    out, (w, h) = componi(prodotto, a.titolo, a.sottotitolo, a.invito, a.formato, a.out)
    print(f"Fatto: {out} ({w}x{h})")


if __name__ == "__main__":
    main()
