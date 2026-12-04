phiarchitect.com
================

**Live Site:** `https://phiarchitect.com <https://phiarchitect.com>`_

Central portal and Studio Log for **phi ARCHITECT**, uniting five peer open-source organizations: **GEOMETOR**, **PHOTON platform**, **phi ARCHITECT**, **phi-WORKS**, and **HARMONIC resonance**.

Build & Logging
---------------

This site is statically generated with `PHOTON publish <https://github.com/photon-platform/publish>`_ (Sphinx + Foundation theme) and logged via `PHOTON clerk <https://github.com/photon-platform/clerk>`_:

.. code-block:: bash

   # Add a new chronological log entry under docsrc/log/
   clerk log --title "Entry Title" --excerpt "One-line summary" --tags "geometor,photon" --category "chronicle"

   # Build HTML + docs/CNAME
   publish build --repo /home/phi/PROJECTS/phiarchitect/phiarchitect.com --jobs 4 --json
