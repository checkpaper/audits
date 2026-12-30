# Intercellular adhesion and the actin cortex (bioRxiv 2026.12.01.770615): consistency check

The bead volume in the Methods has the wrong exponent, and the reference list has two duplicated entries and one entry with names swapped.

## Paper

- Title: Intercellular adhesion triggers a mechanical transition in the actin cortex
- bioRxiv: [10.64898/2026.12.01.770615v1](https://www.biorxiv.org/content/10.64898/2026.12.01.770615v1) (the version checked, sha256 `4c0e7d36…62afb13`)
- CheckPaper report: [checkpaper.app/r/cdfyb2wzva](https://checkpaper.app/r/cdfyb2wzva)

## Findings

1. Methods, Magnetic pincher, l. 1231 (p. 23): "with V the volume of the bead (4/3 πr² with r the bead radius)". A sphere's volume is (4/3)πr³; (4/3)πr² has units of area. V enters m(B) = V·M(B) (l. 1230) and so the force F (l. 1223).
2. References [44] and [70] are the same entry (Benjamin et al., J Cell Biol 189, 339–352, 2010), and so are [58] and [94] (Martins et al., Cell 188, 2540–2559.e27, 2025).
3. Reference [32] lists its authors as "Reda, B., Alphée, M., Julien, H. & Olivia, du R.": given and family names are swapped. Julien Heuvingh and Olivia du Roure are authors of this preprint.

Not counted as a finding: the induced field from a neighbour bead is written B_ind(x) = μ0·m/(4πx³) (l. 1238). For point dipoles aligned along the field, as the chains are modelled (l. 1240), the on-axis field is μ0·m/(2πx³); μ0·m/(4πx³) is the field beside the dipole. We asked the authors which one the analysis uses.

## Reproduce

```bash
pip install -r ../../requirements.txt
python verify.py
```

The script downloads bioRxiv 10.64898/2026.12.01.770615v1 and checks its hash. The PDF draws small digits with private glyphs, so it reads the glyphs for 1 and 2 from the subscripts of m1(B) and m2(B) on the same page and shows that the exponent on r is the 2. It then finds the duplicated entries and reference [32] in the reference list.

## Status

Asked the corresponding authors by email on 2026-12-30.

## Author response

None yet.
