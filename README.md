# Finite orbits and the arithmetic of angles

Nicholas Perry · [ORCID 0009-0006-4412-4445](https://orcid.org/0009-0006-4412-4445) · Independent researcher, Council Bluffs, Iowa

27 December 2026 · Unified research draft · Revision 3 · Archive [doi:10.5281/zenodo.25676835](https://doi.org/10.5281/zenodo.25676835) (all versions)

Start with [finite-orbits.pdf](finite-orbits.pdf). Its bookmarks follow the sections. The complete editable manuscript, both vector figures and the bibliography are in [finite-orbits.tex](finite-orbits.tex). This repository works offline without any of the four repositories.

## Reading guide

| Pages | Section | Main result | Verification under `checks/` |
|---|---|---|---|
| 1–3 | §1 | Theorem 1.1 relates a marked chord to lattice frequencies and the exact denominator of a Gutkin angle's chord value | `check_links.py` |
| 3–8 | §2 | Theorem 2.1 classifies cyclic kites. Proposition 2.5 gives every admissible radius | `check_kites.py`, `check_links.py` |
| 8–11 | §3 | Theorem 3.1 gives a direct proof of uniqueness of the billiard harmonic and the classification | `check_gutkin.py`, `check_gutkin_1000.cpp` |
| 12–17 | §4 | Theorem 4.1 classifies rational relations at unit mass. Corollary 4.8 imposes wave-number conservation | `check_kg.py` |
| 18–20 | §5 | Theorem 5.1 gives homogeneous polytopes with irreducible transitive subgroups and a nonspherical centered ellipsoid | `check_polytopes.py`, `check_links.py` |
| 21–23 | §6 and back matter | Finite certificates, scope, preparation note and references | `check_factors.py`, `stress_checks.py` |

## Prior work

The kite criterion extends Leader, Russell and Walters and Eberhard, and the radius-one host adapts Speyer's construction. The billiard classification is due to Gutkin conditionally and to [Wei Xie](https://doi.org/10.5281/zenodo.24432644), who proved it first; §3 gives a different direct proof and claims no priority. The lattice theorem answers a question of Christov, and the polytopes answer Question 2 of Berestovskiĭ and Nikonorov.

## Revision 3

- The PDF uses the house layout of the other notes, with the author's ORCID and affiliation on page 1.
- A prior-work paragraph above the abstract credits the earlier authors.
- The archive DOI appears on page 1 and in the new "Archive and code" paragraph on page 22. The mathematics is unchanged.

## Revision 2

- **Gutkin.** [Wei Xie’s preprint](https://zenodo.org/records/24432644) appeared on 22 November 2026. Section 3 cites its Theorem 2.2, Lemma 2.3 and Corollaries 8.7 and 8.9. The general disjointness proof works directly with two indices. The separate finite certificate in §6.1 uses factor evaluations from Xie. There is no priority claim for the classification.
- **Polytopes.** Section 5.3 now identifies the possible groups by Jordan’s prime-cycle theorem. The preceding irreducibility argument is independent of this identification.
- **References.** The kite citation now specifies Corollaries 7.4 and 7.5. The lattice citation to the EPL article retains equations (13)–(14) and the discussion following (17).

## Companion repositories

The original commits identify the sources used to assemble the four proofs. The revised commits link to each standalone paper and its expanded checks. The section numbers below refer to this manuscript.

| Section | Paper and repository | Original | Revised |
|---|---|---|---|
| §2 | [cyclic-kites](https://github.com/luckyseoul/cyclic-kites) | [`5357f5a`](https://github.com/luckyseoul/cyclic-kites/tree/5357f5a049c1a075457fda0bedd34592e8b1dd39) | [`02a9152`](https://github.com/luckyseoul/cyclic-kites/tree/02a91527acbac94423ae77804bea32a58832a8f7) |
| §3 | [gutkin-billiards](https://github.com/luckyseoul/gutkin-billiards) | [`31bd4cf`](https://github.com/luckyseoul/gutkin-billiards/tree/31bd4cff5fa0e6b35281ac3796b0e63c6734bca6) | [`b0db861`](https://github.com/luckyseoul/gutkin-billiards/tree/b0db8614edfffeffc6b589728afaacafd06f55ad) |
| §4 | [klein-gordon-resonances](https://github.com/luckyseoul/klein-gordon-resonances) | [`3d9ab68`](https://github.com/luckyseoul/klein-gordon-resonances/tree/3d9ab68a2590beed8a780d4ec23b174bc78f0799) | [`92fa875`](https://github.com/luckyseoul/klein-gordon-resonances/tree/92fa87562c151862f6b2a0a8294ce0195e6c8e48) |
| §5 | [irreducible-polytopes](https://github.com/luckyseoul/irreducible-polytopes) | [`f418d71`](https://github.com/luckyseoul/irreducible-polytopes/tree/f418d71207eb9f22569202760f409ac327bfda1d) | [`6354aad`](https://github.com/luckyseoul/irreducible-polytopes/tree/6354aad0bc9e31b682adfea760d7d85cbce68cf4) |

The combined draft adds the common chord theorem, the construction of all larger radii (§2.4), a second divisibility proof (§3.3), the limits of the chord criterion (§4.6) and the exposed-edge proof (§5.2). The kite section credits Speyer's earlier permutation-matrix construction. The polytope argument uses finite group actions alone. The manuscript records AI contributions on page 22. It has not undergone independent human peer review.

## Check the mathematics

For the full run from the repository root, use Python 3.9 or later with a C++17 compiler.

```sh
python3 verify.py --full
```

The default compiler is `c++`. Set `CXX` to another compiler executable if needed. The runner uses a temporary directory and stops at the first failure. The expected output appears in [verification.txt](verification.txt).

For Python alone run `python3 verify.py`. This runs seven programs, covering 8,001 polynomial pairs through index 128, the separate irreducibility and valuation checks for 4–1000, lattice periods 1–600, two kite examples, five lengths of the radius construction and three polytope sizes. The eighth program in the full run independently verifies all 498,501 index pairs through 1000 by modular gcds. These exact finite tests supplement the general proofs.

## Rebuild the PDF

Use a current TeX Live installation with pdfLaTeX, Latin Modern, AMS packages, TikZ, tcolorbox, microtype, geometry, booktabs, xcolor, fancyhdr, titlesec, enumitem, needspace, caption, hyperref and bookmark.

```sh
pdflatex -interaction=nonstopmode -halt-on-error finite-orbits.tex
pdflatex -interaction=nonstopmode -halt-on-error finite-orbits.tex
```

The included PDF was built with `SOURCE_DATE_EPOCH=1798351200`. Output bytes can vary with TeX installations. Before rebuilding or editing, use `sha256sum -c SHA256SUMS` to verify the distributed files.

## Cite

Nicholas Perry, *Finite orbits and the arithmetic of angles*, research preprint, Zenodo, 2026. [doi:10.5281/zenodo.25676835](https://doi.org/10.5281/zenodo.25676835). This DOI covers all versions. Machine-readable metadata is in [CITATION.cff](CITATION.cff).

## License

The paper and figures are released under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), matching the Zenodo record.
