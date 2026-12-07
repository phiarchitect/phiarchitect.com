:type: log
:date: 26.341-070600
:author: phi ARCHITECT
:categories: chronicle, orders, architecture, information, library
:tags: orders, vitruvius, palladio, lcc, mountangel, aalto, ingetrazo, freecad, scriptorium, publish
:image: vitruvius_doric_temple.svg
:description: Wave 1B of Famous Orders capture goes live — Marcus Vitruvius Pollio's De Architectura (Books I, III & IV) with Andrea Palladio's 1567 Venetian frontispiece, Morgan & Warren's 1914 plates, and watertight 3D temple porticos, plus the 50-folio Library of Congress Classification Outlines (B/BX, N/NA, Q/QA-QR, Z/ZA) wired spatially to Alvar Aalto's Mount Angel Abbey Library.

=============================================================================
Wave 1B — Capturing Vitruvius (*De Architectura*) & Mount Angel LCC Schedules
=============================================================================

*December 7, 2026* — Wave 1B completes the opening architectural and bibliographic foundation of Phase 2 across the **Five-Org Orders Constellation**: uniting antiquity's sole surviving architectural treatise (`phiarchitect/vitruvius`) with the living **Library of Congress Classification (LCC)** schedules (`photon-platform/orders/lcc/`) that organize **Alvar Aalto's Mount Angel Abbey Library** — where Vitruvius himself sits on the Mezzanine shelf at ``NA2515``.

----

1. ``phiarchitect/vitruvius`` (`v0.1.0`) — *De Architectura* (Books I, III & IV)
--------------------------------------------------------------------------------

Captured from two complementary public-domain primary witnesses — **Andrea Palladio's 1567 Venetian woodcut frontispiece** from Daniele Barbaro's edition (McGill Blackader-Lauterman ``NA2515 .V815 1567``) paired with **Morris Hicky Morgan & Herbert Langford Warren's 1914 Harvard illustrated edition** (``vitruviustenbook00vitruoft``, library-stamped ``NA 2515 V7 1914``) across **100 archival folios**, **17 inverted dark-plate architectural drawings**, and **17 chapter units** registered first in the site `<header>` bar:

- **Book I (*Principles, Triad & Wind Rose*)**: ``fabrica et ratiocinatio``, the six principles of order (*ordinatio*, *dispositio*, *eurythmia*, *symmetria*, *decor*, *distributio*), the Vitruvian Triad (*firmitas–utilitas–venustas*), fortification geometry, and Vitruvius's geometric gnomon construction of the Eight-Wind / Sixteen-Sector urban street grid.
- **Book III (*Symmetry, Five Intercolumniations & Ionic Order*)**: Human-body modular symmetry (*circle* & *square*), the seven temple plan typologies, all five intercolumniation species (*Pycnostyle* ``1½ D``, *Systyle* ``2 D``, *Eustyle* ``2¼ D`` side / ``3 D`` center, *Diastyle* ``3 D``, *Araeostyle* ``> 3 D``), *scamilli impares* stylobate curvature, and Herbert Langford Warren's landmark comparative plate placing **Vitruvius's Ionic Order directly beside Vignola's Order** (rotated upright on folio ``0071``).
- **Book IV (*Corinthian, Doric Triglyph Module & Tuscan Temples*)**: Callimachus's Corinthian capital, timber tectonic origins of triglyphs/mutules/dentils, and vision-verified exact Doric modular facade sums from Morgan folios ``0084``–``0087`` — confirming ``27 M`` (tetrastyle) and ``42 M`` (hexastyle) for diastyle bays (``15/2 M`` side, ``10 M`` central) alongside ``19½ M`` and ``29½ M`` for systyle monotriglyphic bays.
- **Paired Exact 2D & Watertight 3D Models**:
  - Exact ``fractions.Fraction`` engines in ``phiarchitect.vitruvius.models.intercolumniation`` verifying Hermogenes's Eustyle front widths (``11½``, ``18``, ``24½ D``), Book III.3.12 height-dependent optical diminution, and all four Book IV.3 Doric identities.
  - Closed 2-manifold 3D Vitruvian temple porticos in ``models/temple_3d.py`` certified strictly watertight (``unpaired_edges == 0``, ``non_manifold_edges == 0`` across all five intercolumniation species — 386 vertices / 680 faces each), exporting Wavefront ``.obj``, **IngeTrazo** BIM/IFC JSON (``IfcSlab``, ``IfcColumn``, ``IfcBeam``, ``IfcRoof``), and **FreeCAD ``maker``** specs.

.. figure:: vitruvius_intercolumniation.svg
   :alt: Vitruvius Book III Five Species of Intercolumniation
   :align: center

   Five Intercolumniation Species rendered at exact column-diameter scale by ``phiarchitect.vitruvius.models.intercolumniation``.

.. figure:: vitruvius_doric_temple.svg
   :alt: Vitruvius Book IV Hexastyle Doric Temple Modular Elevation
   :align: center

   Hexastyle Diastyle Doric Elevation (42 M) verifying ``1 M`` triglyphs, ``1½ M`` square metopes, and ``1/9`` pediment pitch.

2. ``photon-platform/orders`` (`v0.3.0`) — Official LCC Outlines (4th Header Codex)
-----------------------------------------------------------------------------------

Consolidated cleanly alongside **Dewey (1876)**, **Linnaeus (1735)**, and **Mendeleev (1869)** inside `photon-platform/orders <https://photon-platform.github.io/orders/lcc/>`_ with all four books registered first in `<header>` (``Dewey (1876) · Linnaeus (1735) · Mendeleev (1869) · LCC Schedules``):

- **50 Vision-Verified Official US Public-Domain Folios**: Complete Library of Congress Classification Outlines for **Class B** (``0001``–``0023``, highlighting ``BX2400–4563`` Monasticism & ``BX3001–3050`` Benedictines), **Class N** (``0024``–``0032``, highlighting ``NA1–9428`` Architecture, Vitruvius ``NA2515``, Vignola ``NA2810–2817``), **Class Q** (``0033``–``0045``, highlighting ``QA440–699`` Geometry, ``QD`` Periodic Chemistry & Crystallography, ``QH–QR`` Natural History), and **Class Z** (``0046``–``0050``, highlighting ``Z679–680`` Library Architecture & ``Z696–698`` Classification & Shelflisting).
- **Executable Mount Angel Spatial Model**: ``photon_platform.orders.models.lcc_schedules`` loads 66 structured official ranges from ``resources/lcc/schedules_na_qa_bx_z.json`` and resolves any call number directly to its physical elevation, birch bookstack zone, and daylight condition in Alvar Aalto's Mount Angel Abbey Library (e.g., ``NA2810 .V5 1562`` → Mezzanine Reference Gallery ``-5'-4"``, ``QA451 .H4 1926`` → Level 1 Lower Stacks ``-28'-6"``, ``Z696 .U4`` → Main Entry ``0'-0"``).

.. figure:: mount_angel_lcc_section.svg
   :alt: Mount Angel Abbey Library Stepped Architectural Section Mapped to LCC Schedules
   :align: center

   Alvar Aalto's Mount Angel Abbey Library (1970) four-level stepped section wired directly to the 50-folio official LCC Outlines.

----

Wave 1B Verification Summary
----------------------------

- ``phiarchitect/vitruvius`` (`v0.1.0`): 100/100 scans · 17 dark plates · 17 units · 0 audit issues · 6/6 pytest (5/5 watertight 3D porticos) · 0 ruff · 0 Sphinx warnings.
- ``photon-platform/orders`` (`v0.3.0`): 4 live header books · 156/156 scans · 44 units · 0 audit issues · 8/8 pytest · 0 ruff · 0 Sphinx warnings.
- ``phiarchitect/orders``: 5/5 pytest · 0 Sphinx warnings · InterSphinx wired to both ``vitruvius`` and ``vignola``.
