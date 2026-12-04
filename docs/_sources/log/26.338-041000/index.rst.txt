:type: log
:date: 26.338-041000
:author: phi ARCHITECT
:categories: chronicle, architecture, mountangel
:tags: mountangel, aalto, ingetrazo, photography, field-survey, bookcases, studio-archive, floor-plans
:image: plan_level3.svg
:description: Organizing 109 November 2026 site-visit photos of Alvar Aalto's Mount Angel Abbey Library, archiving raw media to Google Drive, plotting all camera stations onto canonical WP #3 floor plans, and rebuilding the 3D model across Lobby, Vestibule, Auditorium, Control Counter, modular bookcases, Reference wavy wall, and Front Offices.

=============================================================================================
Mount Angel Abbey Library: Field Survey, Camera-Station Floor Plans & Deep Interior Rebuild
=============================================================================================

*December 4, 2026* — Following our November 20, 2026 return visit to Alvar Aalto's **Mount Angel Abbey Library (1970)**, we ran an end-to-end field-verification and parametric reconstruction pass in `phiarchitect/mountangel <https://phiarchitect.github.io/mount_angel/>`_: organizing all **109 site-visit photographs**, backing up raw media off-GitHub to Google Drive, plotting every camera station onto canonical ``WP #3`` architectural plans, correcting archival F-series sheet labels, and rebuilding the **IngeTrazo** 3D model to reconcile every newly photographed interior space.

----

1. Organizing the Site-Visit Photography & Off-GitHub Media Archive
-------------------------------------------------------------------

Eight Google Photos albums from the November 20, 2026 visit (``12:11:48–13:51:15 PST``, ``4000×2252`` originals, **109 files / 108 unique**, **356.44 MB**) were unpacked into eight structured architectural zone folders under ``references/photos/2026-11-20_visit/``:

.. list-table::
   :header-rows: 1
   :widths: 30 14 26 30

   * - Architectural Zone
     - Photos
     - Time Span (PST)
     - Primary Model Evidence
   * - ``exterior/``
     - 24
     - 13:12:08 – 13:51:15
     - Entry canopy egg-crate soffit, cruciform timber-stave columns, Auditorium louvered clerestories
   * - ``lobby-vestibule/``
     - 10
     - 12:11:48 – 12:12:46
     - 3-single-door Vestibule 316, dark quarry tile, 3×3 Aalto ring fixtures, Grid 4 glazed partition, S-curved coat screen
   * - ``auditorium/``
     - 11
     - 12:13:14 – 12:14:20
     - Floating slatted acoustic canopy, flared SE stage shell, curved vertical-batten AV wall, fluted concrete, Artek webbing chairs
   * - ``control-desk-entrance/``
     - 14
     - 12:16:54 – 12:18:24
     - 3 carpeted entry steps, polycentric smooth-birch Control Counter + raised bronze rail, 7-fin West wall, East curved screen
   * - ``reference-area/``
     - 10
     - 12:30:01 – 12:31:18
     - Double-inflected wavy plaster wall, Staff Door 323 + carpeted ramp, E–W birch barrier fence, 2-tier indirect cove ceiling
   * - ``rare-books/``
     - 6
     - 12:37:56 – 12:38:41
     - Level 2 Room 220 locked slatted-glass birch perimeter cabinetry & sloped display vitrine
   * - ``mezzanine/``
     - 14
     - 12:16:42 – 12:41:40
     - Built-in solid birch curved bookwall + L-returns, concealed overhead cove glow, standoff raised birch parapet lamp rail
   * - ``stacks-lower-rooms/``
     - 20
     - 12:32:21 – 12:45:45
     - Cantilevered olive-grey modular steel stacks, 13-batten OPEN birch end-screens, L2 top light bars, cubicles 225–244, Seminars 214/216

- **Git & Cloud Archive Hygiene**: Raw ``*.jpg`` masters and ``480px`` EXIF-transposed ``.thumbs/`` are git-ignored in ``.gitignore`` (keeping only lightweight ``INDEX.md``, ``PHOTO_GUIDE.md``, ``photo_stations.json``, SVG plans, and ``photo_map.html`` in Git) and archived directly to Google Drive via ``photon-platform/studio``'s no-symlink ``rclone`` pipeline:

  .. code-block:: bash

     studio archive sync references/photos/2026-11-20_visit \
       phiarchitect/mountangel/references/photos/2026-11-20_visit --direction push

----

2. Plotting All 109 Camera Stations on Canonical ``WP #3`` Floor Plans
-----------------------------------------------------------------------

To establish an unambiguous spatial link between each photograph, Aalto's original drawings, and the 3D coordinate system, we built a deterministic generator (``scripts/build_visit_photo_map.py``) driven by ``photo_stations.json``—recording each station's canonical ``(x_ft, y_ft, yaw_deg, fov_deg)`` in ``WP #3`` architectural feet alongside subject notes, confidence flags, and identified model gaps.

- **Three Registered SVG Key Maps**: Rendered vector floor plans for **Level 3**, **Level 2 + Mezzanine**, and **Exterior / Site**, visually verified through Inkscape rasterization with zero warnings.
- **Interactive Verification Workbench (``photo_map.html``)**: Self-contained browser map allowing interactive drag-pin / drag-aim adjustment, per-photo verification checklists, JSON export, and clickable **Related Archival Drawing Sheets** opening Aalto's corresponding blueprint scans directly in a lightbox.

.. figure:: plan_level3.svg
   :alt: Level 3 Floor Plan with plotted camera stations for Lobby, Auditorium, Entry, Control Desk, and Reference Area
   :align: center

   Level 3 canonical ``WP #3`` key plan plotting camera positions and aim cones across Lobby 317, Auditorium 327, Entry 318, Control Area 319, and Reference / Public Catalogue 315.

.. figure:: plan_level2_mezz.svg
   :alt: Level 2 and Mezzanine Floor Plan with plotted camera stations for Mezzanine, Stacks, Rare Books, and Lower Rooms
   :align: center

   Level 2 and Mezzanine key plan mapping Mezzanine, concentric steel stack aisles, Room 220 Rare Books, frosted-glass cubicles, and East Flank Seminars 214/216.

.. figure:: plan_exterior.svg
   :alt: Exterior Site Plan with plotted camera stations around Mount Angel Abbey Library
   :align: center

   Exterior site key plan plotting all 24 exterior stations around the South Entry Canopy, East/South Auditorium clerestories, North bluff curtain bays, and Abbey Quad approaches.

----

3. Archival Drawing Forensics & Three Reconciled Dossiers
---------------------------------------------------------

Cross-checking the November 2026 photography against high-zoom crops of Aalto's 47 construction sheets produced three structured architectural dossiers under ``references/drawings_dossier/`` and surfaced a critical archival sheet-numbering fix in ``references/drawings_index.md``:

- **F-Series Title-Block Correction**: Direct inspection of the original title blocks corrected the stack layout sheet mapping—``29-f1`` is **Stack Layout Level #2** (three concentric tiers + Benedictina 216), ``30-f2`` is **Stack Layout Level #3** (20 radial ranges + 14 East Diagonal wall units + Vault 342), and ``31-f3`` is **Level 1 Stack Layout** (two concentric rings outside the 5-sided retaining wall).
- **Dossier 01 (``01_lobby_auditorium_entry.md``)**: Reconciles Sheets ``05-a5``, ``10-a10``, ``11-a11``, ``12-a12``, ``16-a16``, ``24-a24``, ``27-a26``, and ``28-a27`` for the Entry Canopy, Vestibule 316, Lobby 317, Entry Area 318, Control Counter 319, and Auditorium 327.
- **Dossier 02 (``02_modular_bookcases_L1_L2_Mezz_L3.md``)**: Distinguishes the library's two modular bookcase architectures—**System A** (built-in solid birch millwork on the Mezzanine and stair counters) vs. **System B** (open cantilevered olive-grey steel library stacks on ``3'-0"`` dark slotted central T-uprights across Levels 1, 2, and 3, with per-floor variations in 13-batten OPEN birch end-screens and overhead fluorescent stack light bars).
- **Dossier 03 (``03_reference_wavy_wall_front_offices.md``)**: Maps ``PUB. CATALOGUE #315``, the double-inflected wavy plaster wall (``PLASTER PTN. TO MICROFILM``), accessibility ramp and Staff Door ``#323``, all West/SW Front Offices (``#300–#314`` on ``05-a5``, ``15-a15``, ``20-a20``), and East ``CIRC. LIBRARIAN #322`` curved glazed/wood-slat screen (``16-a16``, ``24-a24``).

----

4. Parametric 3D Model Reconstruction Upgrades
----------------------------------------------

Working across eight modular Python builders in ``ingetrazo_3d/components/`` (including the new ``front_offices_and_ref.py``), we rebuilt every reconciled zone as strictly closed 2-manifold solids:

- **South Entry Canopy, Pergolas & Vestibule 316** (``envelope_and_south_wing.py``, ``south_wing_interiors.py``): Recessed white egg-crate coffered canopy soffit with dark steel perimeter fascia; all 9 canopy and pergola columns rebuilt as cruciform steel downspout pipes clad in 4 beveled vertical timber staves terminating ``~10"`` above square concrete plinths (``28-a27`` Det. 3); both outer and inner Vestibule screens updated to **3 single glazed bronze doors separated by narrow fixed sidelights**.
- **Lobby 317 & Auditorium 327** (``south_wing_interiors.py``, ``envelope_and_south_wing.py``): Dark-brown quarry-tile Lobby floor finish, full-width Grid 4 glazed Lobby-to-Entry partition + sloped birch display vitrine, 3×3 Aalto tiered concentric-ring ceiling luminaires, and freestanding ``~6'-6"`` S-curved vertical birch coat-rack island; Auditorium 327 rebuilt with fluted concrete South/West walls, continuous curved vertical-batten birch North / AV Booth 328 wall (removing the nonexistent open glass slot), flared cantilevered horizontal-slat SE acoustic stage shell + grand piano, Artek woven-webbing chairs, East rear EXIT door, East/South/SW wrapping louvered clerestory ribbons, and Aalto's **free-form floating open slatted-wood acoustic ceiling canopy** (``10-a10``) inside a white plaster perimeter soffit with 9 flat-ring stem pendants.
- **Entry Area 318 & Polycentric Control Counter 319** (``level3_reading_room.py``, ``roof_and_skylights.py``): Extended the carpeted ``+1'-4"`` upper landing north to ``Y = -12.8 ft`` with **3 carpeted entry steps** (``Y = -12.8..-8.8 ft``) and flanking bronze wall handrails; replaced the slatted circular desk with Aalto's compass-drafted **polycentric smooth-birch keyhole Control Counter** (``27-a26`` around ``WP #3`` and ``WP "X"``) stepping ``+8"`` up across the entry steps with matte-black linoleum top, raised ``1 5/8"`` dark-bronze handrail on stanchions, ``BOOK RETURN`` chute, and NE Dutch Door; rebuilt the West Entry white-brick wall with its **7 angled birch louver fins** (``24-a24`` Det. 41), rounded plaster bullnose pier, and **east–west open vertical-birch slatted barrier fence** to the security gates; added vertical hemlock slat oculus collars and indirect outer uplight cove to the Control Desk drum ceiling.
- **Modular Bookcase Systems Across All Four Levels** (``aalto_bookcases.py``, ``level3_reading_room.py``, ``lower_levels.py``):
  - **Level 3 (``30-f2``)**: **20** double-faced cantilevered olive-grey steel ranges (``3'-0"`` module, 7 shelf tiers, slim central slotted steel uprights open front-to-back, **13-batten OPEN birch end-screens on both ends** rising ``+0.14 m`` above the dark steel canopy with white call-number bars, no top light bars), preserving the axial Ray D vista to H-Col D, plus single-sided modular steel wall runs along the East Diagonal.
  - **Mezzanine (``13-a13``)**: Concealed warm linear overhead cove glow on the curved solid-birch Reference Bookwall and both 90° L-corner returns (``end_slats="none"``), plus the **standoff-mounted raised birch parapet lamp rail**.
  - **Level 2 (``29-f1``)**: **3 concentric tiers** (**9** inner-well stubs + **12** middle + **22** outer = 43 ranges, strictly clearing columns and switchback stairs) with 13-batten open birch end-screens on both ends **and** integrated overhead linear fluorescent light bars.
  - **Level 1 (``31-f3``)**: **2 concentric archival rings** (**13** inner outside the 5-sided retaining wall + **24** outer = 37 ranges) with clean steel end frames and overhead stack light bars.
- **Reference Area Wavy Wall & Complete Front Office Separations** (``front_offices_and_ref.py``):
  - Replaced the backwards catalog wall with Aalto's true **double-inflected wavy white plaster wall** (``PLASTER PTN. TO MICROFILM``) running north from Grid 4 along the carpeted accessibility ramp and recessed glazed Staff Door ``#323``, bowing gracefully, stepping up from the ``+10'-5 1/2"`` South ceiling into the ``+11'-4"`` Fan ceiling, and meeting round column ``South_W1``—complete with bent birch baseboard, wall clock, Grid 4 tackboard wall, 4-station Artek computer tables, Reference Librarian desk, and 6 round drum ceiling lights.
  - Modeled the complete **West/SW Front Office separation** (``#300–#314``): full-height bronze plate-glass separation between Lobby 317 and Corridor 306, angled ``Ray A`` North wall of Microfilm 311 with both birch doors and slatted wood Fire Hose Cabinet screen (``24-a24`` Det. 16), enclosed Stair #4 & Elevator core, ramped Corridor 305, clerical wire-glass reception wall for Secretary 307, clerestory transom to Librarian 308, Staff Room 310 / Rest 309 / Janitor 312, Cataloging 304 wire-glass transom corridor wall, Reproduction 303, and Dark/Print/Microfilm Labs 300–302.
  - Upgraded the **East Front Office** (``CIRC. LIBRARIAN #322`` & ``STORAGE #323``) curved throat wall to Aalto's ``24-a24`` Det. 20 & 39 **painted wainscot + clear glass + open standoff vertical wood-slat screen** continuing across Bays 0–2 of the diagonal glass partition, plus high clear-glass clerestory transom to Periodicals Lounge 324.

.. figure:: 01_level3_plan_cutaway.png
   :alt: Level 3 Plan Cutaway showing Lobby, Auditorium, Control Counter, Reference Wavy Wall, Front Offices, and 20 Modular Steel Bookstacks
   :align: center

   Rebuilt Level 3 cutaway plan showing the 20 radial modular steel stacks, compass-arc Control Counter, Reference wavy wall, Lobby 317 quarry tile and coat screen, Auditorium 327 stage and seating, and West/East Front Office separations.

.. figure:: 08_ref_wavy_wall_iso.png
   :alt: Isometric cutaway of Reference Area wavy plaster wall, accessibility ramp, Staff Door 323, and Ray-A Microfilm doors
   :align: center

   Isometric cutaway of Reference Area ``PUB. CATALOGUE #315``: double-inflected wavy plaster wall, carpeted accessibility ramp and Staff Door ``#323``, east–west birch barrier fence, 7-fin birch louver aperture, and ``Ray A`` North doors + slatted fire-hose screen.

.. figure:: 06_bookcase_closeup_iso.png
   :alt: Close-up isometric render of Level 3 modular cantilevered olive-grey steel bookstacks with 13-batten open birch end-screens
   :align: center

   Close-up isometric verification of the upgraded Level 3 modular steel stacks: 7 cantilevered olive-grey steel shelf tiers, central dark slotted steel uprights, dark steel canopy, and 13-batten OPEN vertical birch end-screens with white call-number bars.

----

5. Build & Topological Verification
-----------------------------------

- **Linting**: ``ruff check`` passed with **0 errors** across all 8 modified and added component modules plus ``scripts/build_visit_photo_map.py``.
- **Strict 2-Manifold Watertightness**: Automated half-edge audit confirmed **``unpaired = 0`` across all 265,312 architectural faces** spanning all 9 closed architectural layers (``265,550`` total faces including the open pre-construction terrain sheet).
- **Exports Rebuilt**: Updated ``ingetrazo_3d/mount_angel_library.igz``, ``mount_angel_library.obj``/``.mtl``, and componentized WebGL2 scene bundle ``docs/overlays/library_3d_scene.json`` (**21,943 hardware-instanced placements**, **19.94 MB** total across 10 layers + 6 components).
