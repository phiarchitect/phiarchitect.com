:type: log
:date: 26.338-033000
:author: phi ARCHITECT
:categories: chronicle, orders, architecture, information, geometry, music, fabrication
:tags: orders, orders-protocol, vignola, lcc, mountangel, dewey, ranganathan, geometor, tonnetz, phi-works, photon, harmonic-resonance
:image: vignola_five_orders.svg
:description: Launching and publishing the complete Five-Org Orders Constellation (v0.1.0) across phiarchitect, photon-platform, geometor, harmonic-resonance, and phi-WORKS — 96 classic works, 104 targeted drawing plates, 5 exact parametric engines, and 5 live GitHub Pages portals.

============================================================================
Launching the Five-Org Orders Constellation (Orders Protocol v1.0 · v0.1.0)
============================================================================

*December 4, 2026* — What started as a single question—*how should we gather classic documents on orders across both architecture and information?*—crystallized into a unified cross-organization program spanning **all five peer ecosystems** of **phi ARCHITECT**.

Every domain we steward rests on classical **orders** (*ordo*, *taxis*, *ordinatio*, *symmetria*): proportional drawing canons, library classification schedules, axiomatic proof hierarchies, harmonic tuning lattices, and dimensional workshop standards. Today we initialized, tested, built, tagged (``v0.1.0``), and published all five ``orders`` repositories live to GitHub and GitHub Pages.

The Shared Gathering, Drawing-Capture & Parametric Process
----------------------------------------------------------

Rather than treating historical treatises as passive PDF archives, all five repositories share one repeatable **6-stage Orders Protocol v1.0** modeled directly on **GEOMETOR Press** and **PHOTON ``publish``**:

.. list-table::
   :header-rows: 1
   :widths: 18 24 58

   * - Stage
     - Artifact & Tooling
     - Discipline & Output
   * - **0. Shelf Registration**
     - ``resources/shelf.json`` + ``catalog.py``
     - Typed catalog tracking canonical work metadata, pillar, ``order_kind``, strict ``rights_status`` (``public_domain``, ``open_standard``, ``copyrighted_reference``), verified archive URLs, targeted **drawing plates**, and **parametric target**.
   * - **1. Rights-Aware Mirroring**
     - ``harvester.py`` → git-ignored ``resources/mirror/``
     - Polite SHA-256 verified downloads recorded in tracked ``resources/provenance.json``. Only public-domain and open-standard works are mirrored automatically; modern copyrighted works remain metadata, analytical diagrams, and crosswalks only.
   * - **2. Folio Ingestion**
     - ``publish folio-ingest`` + ``--optimize-scans``
     - 300-DPI lossless ``<NNNN>.png`` primary scans and 100% folio classification in ``structure_map.json``.
   * - **3. Vision & Drawing Capture**
     - Multimodal vision + ``publish folio``
     - **Never rely on PDF OCR.** Transcribe primary witnesses via vision; calibrate proportional plates, molding constructions, knowledge trees, and *Tonnetz* lattices as interactive ``.euclid-graphic`` SVGs (``>= 95%`` ink overlap), preserving genuine woodcuts and copperplates as inverted dark-plate rasters.
   * - **4. Codex Compilation**
     - ``publish assemble`` + ``publish build``
     - Multi-track ``:layout: book`` Digital Scriptorium editions with original language, direct-voice English semantic translation, summaries, and notes.
   * - **5. Parametric Execution**
     - ``src/*/orders/parametric.py``
     - Strict content/code separation: exact-rational (``fractions.Fraction``) and exact symbolic (``SymPy`` / ``geometor.model``) Python engines executing the historical orders into standalone SVG plates, JSON specifications, SKOS vocabularies, and live cross-org crosswalks.

----

The Five Live ``orders`` Repositories (``v0.1.0``)
--------------------------------------------------

.. list-table::
   :header-rows: 1
   :widths: 22 14 14 14 36

   * - Repository
     - Seed Canon
     - Verification
     - Tag / CI
     - Live Links
   * - **``phiarchitect/orders``**
     - 22 works / 29 plates
     - 5 pytest · 0 ruff · 0 Sphinx warn
     - ``v0.1.0`` · ✓
     - `Site <https://phiarchitect.github.io/orders/>`_ · `GitHub <https://github.com/phiarchitect/orders>`_
   * - **``photon-platform/orders``**
     - 24 works / 25 plates
     - 4 pytest · 0 ruff · 0 Sphinx warn
     - ``v0.1.0`` · ✓
     - `Site <https://photon-platform.github.io/orders/>`_ · `GitHub <https://github.com/photon-platform/orders>`_
   * - **``geometor/orders``**
     - 16 works / 16 plates
     - 5 pytest · 0 ruff · 0 Sphinx warn
     - ``v0.1.0`` · ✓
     - `Site <https://geometor.github.io/orders/>`_ · `GitHub <https://github.com/geometor/orders>`_
   * - **``harmonic-resonance/orders``**
     - 18 works / 18 plates
     - 4 pytest · 0 ruff · 0 Sphinx warn
     - ``v0.1.0`` · ✓
     - `Site <https://harmonic-resonance.github.io/orders/>`_ · `GitHub <https://github.com/harmonic-resonance/orders>`_
   * - **``phi-WORKS/orders``**
     - 16 works / 16 plates
     - 3 pytest · 0 ruff · 0 Sphinx warn
     - ``v0.1.0`` · ✓
     - `Site <https://phi-works.github.io/orders/>`_ · `GitHub <https://github.com/phi-WORKS/orders>`_
   * - **Constellation Total**
     - **96 works / 104 plates**
     - **21/21 pytest · 0 errors · 0 warnings**
     - **5/5 live**
     - Shared **Orders Protocol v1.0**

1. ``phiarchitect/orders`` — Architectural Orders, Drawing Plates & Building Prescriptions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Anchors `phiarchitect/fabrica <https://phiarchitect.github.io/fabrica/>`_ and `phiarchitect/holonica <https://phiarchitect.github.io/holonica/>`_ with 22 foundational works spanning **Vitruvius**, **Alberti**, **Serlio**, **Vignola (1562 — Pilot #1)**, **Palladio**, **Scamozzi**, **Perrault**, **Gibbs**, **Chambers**, **Durand**, **Semper**, **Owen Jones**, **Viollet-le-Duc**, **Le Corbusier**, **Habraken**, **Christopher Alexander**, **Stewart Brand**, **CI/SfB**, **CSI MasterFormat / UniFormat**, **ISO 12006-2 / OmniClass / IFC**, ***Leyes de Indias* (1573)**, and **Alvar Aalto's Mount Angel Abbey Library**.

- **Parametric Engine**: Exact ``fractions.Fraction`` implementation of **Vignola's Five Orders** verifying the canonical ``1/3`` pedestal and ``1/4`` entablature laws (``19/12`` total height cadence), exact lower-third cylindrical / upper-two-thirds parabolic entasis, eight classical molding profiles, a 6-master column slenderness comparison matrix, and IngeTrazo/IFC JSON spec export.
- **Building Classification Crosswalk**: Aligns architectural elements across **UniFormat**, **CSI MasterFormat**, **CI/SfB**, **OmniClass**, **buildingSMART IFC**, **Stewart Brand 6S**, ``fabrica.TradeDivision``, ``holonica.OrganSystem``, and **Library of Congress ``NA``/``TH``** call classes.

.. figure:: vignola_five_orders.svg
   :alt: Vignola 1562 Five Classical Orders Parametric Elevation
   :align: center

   Exact-rational elevation of Vignola's Five Classical Orders generated by ``phiarchitect.orders.parametric``.

2. ``photon-platform/orders`` — Library Systems, Knowledge Trees & Faceted Orders
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Extends `photon-platform/engelbart <https://photon-platform.github.io/engelbart/>`_ and `photon-platform/nelson <https://photon-platform.github.io/nelson/>`_ across 2,300 years of knowledge organization—from **Callimachus**, **Porphyry**, **Ramon Llull**, **Conrad Gessner**, **Petrus Ramus**, **Francis Bacon**, **Gabriel Naudé**, **John Wilkins (1668)**, **Diderot & d'Alembert's 1751 *Système figuré***, and **Linnaeus** through **Library of Congress Classification (LCC)**, **Melvil Dewey's 42-page 1876 first edition**, **Charles A. Cutter**, **Paul Otlet / UDC / *Mundaneum***, **S. R. Ranganathan (Colon Classification / PMEST)**, **Henry Bliss**, **Herbert Simon**, **Arthur Koestler**, **E. F. Codd**, **Richard Saul Wurman (LATCH)**, **Stiny & Gips Shape Grammars**, and **W3C SKOS**.

- **Mount Angel Abbey Library ↔ LCC Bridge**: Because Alvar Aalto's **Mount Angel Abbey Library** (`phiarchitect/mountangel <https://phiarchitect.github.io/mount_angel/>`_) uses **Library of Congress Classification**, ``photon_platform.orders.parametric`` implements the full 21-class ``A–Z`` LCC model, a canonical LCC call-number parser & shelf-order sorter, and ``MOUNT_ANGEL_SHELF_MAP`` mapping LCC schedules (``A/Z``, ``B/BX/NA``, ``B–F/M/N/P``, ``G–L/QA/TH/Z``) onto Aalto's four stepped architectural levels.
- **Faceted Synthesis & SKOS**: Executable **Dewey 1876** ten-class table, **Ranganathan PMEST** colon-notation synthesizer (highlighting how library facet theory directly birthed architectural **SfB** and **OmniClass**), six-order concordance, and native **W3C SKOS JSON-LD** export.

.. figure:: information_orders_morphologies.svg
   :alt: Three Structural Morphologies of Information and Library Orders
   :align: center

   Enumerative Shelf Trees (LCC / Dewey) vs. Faceted Lattices (PMEST / SfB) vs. Hypergraphs & Holarchies (Engelbart / Nelson / Koestler).

3. ``geometor/orders`` — Exact Symbolic Proportional, Polyhedral & Symmetry Orders
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Synthesizes 16 foundational canons across sister **GEOMETOR** codices (**Euclid**, **Pappus**, **Hilbert**, **Nicomachus**, **Pacioli**, **Dürer**, **Hambidge**, **Plato**, **Kepler**, **Felix Klein**, **Coxeter**, **Fedorov/Pólya**, **Lemoine**, **D'Arcy Thompson**, and GEOMETOR ``levels`` / ``trees``) with zero floating-point approximation:

- **Pure Straightedge-and-Compass Dynamic Symmetry**: ``build_dynamic_symmetry_model()`` constructs the full root-rectangle and golden-section order ladder (``1 → √2 → √3 → 2 → √5 → φ``) via targeted intersections in ``geometor.model.Model(..., auto_intersect=False)``, verified symbolically over exact SymPy quadrances and rendered natively by ``geometor.explorer``.
- **Exact Algebraic Classifiers**: Metallic means (``x² - n·x - 1 = 0``), Palladio Book I Ch. 21 harmonic room ratios, symbolic **Schläfli** angular-defect proof separating the 5 Platonic solids (``1/p + 1/q > 1/2``), 3 Euclidean tilings (``= 1/2``), and hyperbolic tessellations (``< 1/2``), and **Felix Klein's 1872 *Erlanger Programm*** invariant hierarchy.

.. figure:: dynamic_symmetry_orders.svg
   :alt: Exact Symbolic Dynamic Symmetry Root-Rectangle and Golden Section Ladder
   :align: center

   Pure straightedge-and-compass Dynamic Symmetry ladder (``O, A, R2, R3, R4, R5, P1``) rendered directly by ``geometor.explorer``.

4. ``harmonic-resonance/orders`` — Tuning Lattices, Modes, Counterpoint & Groove Cycles
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Reunites music with geometry and architecture in the classical **Quadrivium** across 18 foundational works: **Euclid (*Sectio Canonis*)**, **Aristoxenus**, **Ptolemy (*Harmonika*)**, **Boethius**, **Zarlino (*Senario*)**, **Leonhard Euler (1739 *Tentamen / Tonnetz*)**, **Helmholtz**, **Harry Partch**, **Guido of Arezzo**, the **Eight Gregorian Church Modes (*Octoechos*)** sung at Mount Angel Abbey (linking ``harmonic-resonance/chants``), **Rameau**, **Fux (*Gradus ad Parnassum*)**, **Hugo Riemann**, **Philippe de Vitry (*Ars Nova*)**, **Euclidean rhythm geometry** (linking ``groove`` & ``midiator``), **Slonimsky**, **Hornbostel–Sachs** decimal organology (modeled directly on Dewey/UDC!), and **MIDI / MusicXML / CSML**.

- **Parametric Engine**: Exact ``Fraction`` Pythagorean 3-limit & Ptolemaic/Zarlino 5-limit scales proving the exact Pythagorean (``531441/524288``) and syntonic (``81/80``) commas, Euler's prime-factor *Gradus Suavitatis* consonance metric, Harry Partch's odd-limit Tonality Diamond, the 8 Gregorian modes, Fux's 5 species, Hornbostel–Sachs classes, and Bjorklund Euclidean groove cycles (Tresillo ``E(3,8)``, Cinquillo ``E(5,8)``, Bossa Nova ``E(5,16)``, West African Bell ``E(7,12)``).

.. figure:: euler_tonnetz_orders.svg
   :alt: Euler 1739 5-Limit Harmonic Tonnetz and Monochord Consonance Ladder
   :align: center

   Euler's 1739 5-limit *Speculum Musicum* (*Tonnetz*) paired with the Ptolemaic/Zarlino monochord string-length and *Gradus Suavitatis* consonance ladder.

5. ``phi-WORKS/orders`` — Joinery Canons, Dimensional Standards, Kinematics & Habitat Permanence
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Grounds physical making and land stewardship (`ingetrazo`, `maker`, `manager`, `propagate`) in 16 classic manuals and standards: **Joseph Moxon**, **André-Jacob Roubo's 382 joinery plates**, **Diderot's *Planches***, **Peter Nicholson**, **Japanese *Kigumi***, **Charles Renard's ISO 3 Preferred Numbers**, **Whitworth & ISO metric screw threads**, **ISO 286 Limits & Fits**, **NIST PS 20 dressed lumber**, ***Machinery's Handbook* (1914)**, **Franz Reuleaux's six lower kinematic pairs**, **Henry Brown's *507 Mechanical Movements***, **ISO 10303 STEP / BOM**, **P. A. Yeomans's Keyline Scale of Permanence**, **Mollison & Holmgren's Permaculture Zones 0–5**, and botanical propagation taxonomies.

- **Parametric Engine**: Exact ``Fraction`` inch-to-millimeter conversion (``1 in = 127/5 mm``), ISO ``M3–M20`` coarse thread tap/clearance/hex tables for FreeCAD ``maker``, NIST PS 20 nominal-vs-actual lumber cross-sections, ISO 3 Renard ``R5/R10/R20`` preferred-size snapping, ISO 286 hole-basis fits, Reuleaux lower-pair DOF tables, and Yeomans Scale of Permanence aligned directly to Stewart Brand's 6S layers and Permaculture Zones 0–5.

.. figure:: fabrication_habitat_orders.svg
   :alt: Fabrication and Habitat Orders: Renard R10, Dressed Lumber, and Permaculture Zones
   :align: center

   Renard R10 preferred-number geometric decade, NIST PS 20 nominal vs. actual lumber sections, and Permaculture Zones 0–5 / Yeomans Scale of Permanence.

----

What Comes Next (Phase 2 — Pilot Archival Harvest & Drawing Capture)
--------------------------------------------------------------------

With all five hubs live, tested, and cross-linked, Phase 2 begins pulling high-resolution public-domain primary witnesses into ``resources/mirror/`` and vetting our first drawing plates side-by-side in ``publish folio``:

- **Architecture (`phiarchitect/orders`)**: Vignola (*Regola delli cinque ordini*, 1562) copperplates & Palladio (*I quattro libri*, Book I, 1570).
- **Library & Information (`photon-platform/orders`)**: Official US public-domain **Library of Congress Classification** schedules (``NA``, ``QA``, ``BX``, ``Z``), Melvil **Dewey (1876)** 42-page first edition, and Diderot & d'Alembert's 1751 ***Système figuré*** fold-out tree.
- **Music (`harmonic-resonance/orders`)**: Euclid's *Sectio Canonis*, Zarlino's *Istitutioni Harmoniche* (1558), and Leonhard Euler's *Tentamen* (1739).
- **Fabrication (`phi-WORKS/orders`)**: Roubo's *L'Art du Menuisier* (1769) and Henry T. Brown's *507 Mechanical Movements* (1868).
