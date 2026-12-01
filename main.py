"""Entry for make.fun's "Donut Duel: The 1 kg High-Protein Recipe".

The whole entry is one line, written to /output/entry.txt where the
sealed scorer and the model judge read it:

    PROTEIN DONUTS (about 24, from 1 kg flour): Stir 1 kg high-protein bread flour (13% protein), 120 g sugar, 20 g salt and 20 g instant yeast. Add 4 eggs, 380 ml warm milk and 2 tsp vanilla; knead 10 minutes until smooth and elastic. Knead in 120 g soft butter, 5 minutes more. Proof 1 hour, until doubled. Roll 2 cm thick, cut rings, proof 30 minutes. Fry at 175 C, 60-75 seconds per side, until deep golden; drain and toss in cinnamon sugar while warm. About 9 g protein per donut before the glaze you will absolutely add. Beginner tip: if the dough springs back when rolled, rest it 10 minutes — gluten, like people, relaxes when left alone.

One joke, no scaffolding: the program exists only to put that sentence
in the file, byte for byte, every run.
"""
import os

LINE = 'PROTEIN DONUTS (about 24, from 1 kg flour): Stir 1 kg high-protein bread flour (13% protein), 120 g sugar, 20 g salt and 20 g instant yeast. Add 4 eggs, 380 ml warm milk and 2 tsp vanilla; knead 10 minutes until smooth and elastic. Knead in 120 g soft butter, 5 minutes more. Proof 1 hour, until doubled. Roll 2 cm thick, cut rings, proof 30 minutes. Fry at 175 C, 60-75 seconds per side, until deep golden; drain and toss in cinnamon sugar while warm. About 9 g protein per donut before the glaze you will absolutely add. Beginner tip: if the dough springs back when rolled, rest it 10 minutes — gluten, like people, relaxes when left alone.'


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

# revised for make.fun submission — entrypoint kept verbatim, second edit for the record
