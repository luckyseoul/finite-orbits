# Finite orbits and the arithmetic of angles

Nicholas Perry · [ORCID 0009-0006-4412-4445](https://orcid.org/0009-0006-4412-4445) · Independent researcher, Council Bluffs, Iowa

27 December 2026 · Unified research draft · Revision 4 · Archive [doi:10.5281/zenodo.25676835](https://doi.org/10.5281/zenodo.25676835) (all versions)

Start with [finite-orbits.pdf](finite-orbits.pdf). Its bookmarks follow the sections. The complete editable manuscript, both vector figures and the bibliography are in [finite-orbits.tex](finite-orbits.tex). This repository works offline without any of the four repositories.

## The unifying result

**Theorem 1.2, page 3.** Label each polytope vertex $S$ by a conjugate algebraic integer $\beta_S$. In the fixed model, a single exact number

$$ X=\sqrt{3-2a}\,(\beta_S-\beta_T) $$

determines the marked angle and the two ordered vertices. The construction works for any chosen finite set of parameters whose conjugates all lie in $(-1,1)$, together with the interior modes of every lattice period. The field may depend on the chosen finite set.

- **Polytopes.** The trace inner product recovers the original geometry up to scale. The alternating group still acts after adjoining the frequencies. Averaging its action recovers the weighted edge vector.
- **Cyclic kites.** Within this domain, a radius-one transitive host exists exactly when $X$ is a difference of conjugate algebraic integers.
- **Gutkin billiards.** For a Gutkin input, the recovered angle has a unique harmonic. Multiplication by the vertex difference preserves its exact chord denominator.
- **Klein–Gordon chains.** The same integrality test detects membership in the integer span of lattice-weighted edges. Part (iii) classifies every rational relation among those edges.

Corollary 6.4 recovers the unordered pair by a relative trace without knowing a period. The original $X$ supplies orientation and angle. Page 27 shows why the trace alone loses information. The fifth billiard harmonic and a period-five mode have the same averaged square on an edge. Only the periodic kite admits a radius-one host.

The four component theorems have independent proofs. Section 6 proves a joint result using all four. The argument uses Galois conjugation and field traces. The [adjacency-gap paper](https://github.com/luckyseoul/galois-spectral-gaps/blob/cac63efd18594ff3d518e1472505035caa60254b/galois-spectral-gaps.pdf) motivates testing a difference under every embedding. Its separation theorem has different hypotheses.

## Reading guide

| Pages | Section | Main result | Verification under `checks/` |
|---|---|---|---|
| 1–4 | §1 | Theorem 1.1 gives the chord test. Theorem 1.2 recovers an angle and an ordered edge | `check_links.py`, `check_galois.py` |
| 4–9 | §2 | Theorem 2.1 classifies cyclic kites. Proposition 2.5 gives every admissible radius | `check_kites.py`, `check_links.py` |
| 9–13 | §3 | Theorem 3.1 gives harmonic uniqueness. Proposition 3.4 proves independence within a single billiard orbit | `check_gutkin.py`, `check_gutkin_1000.cpp` |
| 13–19 | §4 | Theorem 4.1 classifies rational relations at unit mass. Corollary 4.8 imposes wave-number conservation | `check_kg.py` |
| 19–22 | §5 | Theorem 5.1 gives irreducible transitive actions and a nonspherical centered ellipsoid. Page 20 gives both spanning proofs. Cyclotomic projections exhibit periodic kites | `check_polytopes.py`, `check_galois.py` |
| 23–28 | §6 | Field construction, trace recovery, denominators and a worked example with 210 vertices | `check_galois.py` |
| 29–31 | §7 and back matter | Finite certificates, scope, preparation note and references | `check_factors.py`, `stress_checks.py` |

## Prior work

The kite criterion extends Leader, Russell and Walters and Eberhard, and the radius-one host adapts Speyer's construction. The billiard classification is due to Gutkin conditionally and to [Wei Xie](https://doi.org/10.5281/zenodo.24432644), who gave an earlier proof. Section 3 gives a different direct proof and claims no priority. The lattice theorem answers a question of Christov, and the polytopes answer Question 2 of Berestovskiĭ and Nikonorov.

## Revision 4

The unified theorem, the cyclotomic basis and projection, the independence result for a billiard orbit and the trace reconstruction are new to this revision. The worked example certifies a totally real splitting field with group $S_{10}$, tests all 43,890 directed edges and singles out one unordered pair among 21,945 by exact reduction at 5. These checks supplement the general proofs. The archive DOI above covers deposited versions. GitHub revisions and Zenodo deposits are tracked separately.

## Revision 3

- The PDF uses the house layout of the other notes, with the author's ORCID and affiliation on page 1.
- A prior-work paragraph above the abstract credits the earlier authors.
- Revision 3 added the archive DOI to the title page and the archive paragraph without changing the mathematics.

## Revision 2

- **Gutkin.** [Wei Xie’s preprint](https://zenodo.org/records/24432644) appeared on 22 November 2026. Section 3 cites its Theorem 2.2, Lemma 2.3 and Corollaries 8.7 and 8.9. The general disjointness proof works directly with two indices. The separate finite certificate (now §7.1) uses factor evaluations from Xie. There is no priority claim for the classification.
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

The earlier combined draft added the common chord theorem, the construction of all larger radii (§2.4), a second divisibility proof (§3.3), the limits of the chord criterion (§4.6) and the exposed-edge proof (§5.2). The kite section credits Speyer's earlier permutation-matrix construction. The manuscript records AI contributions in §7. It has not undergone independent human peer review.

## Check the mathematics

For the full run from the repository root, use Python 3.9 or later with a C++17 compiler.

```sh
python3 verify.py --full
```

The default compiler is `c++`. Set `CXX` to another compiler executable if needed. The runner uses a temporary directory and stops at the first failure. The expected output appears in [verification.txt](verification.txt).

For the new example alone, run `python3 -I -B -O checks/check_galois.py`.

For Python alone run `python3 verify.py`. This runs eight programs, covering 8,001 polynomial pairs through index 128, the separate irreducibility and valuation checks for 4–1000, lattice periods 1–600, two kite examples, five lengths of the radius construction, three polytope sizes and the Galois example. The ninth program in the full run independently verifies all 498,501 index pairs through 1000 by modular gcds. These exact finite tests supplement the general proofs.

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
