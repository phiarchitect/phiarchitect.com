"""Sphinx configuration for phiarchitect.com."""

from __future__ import annotations

import os
from pathlib import Path

from photon_platform.publish.global_conf import *  # noqa: F403

_REPO_ROOT = Path(__file__).resolve().parents[1]
_WORKSPACE_ROOT = _REPO_ROOT.parent
_PROJECTS_ROOT = _WORKSPACE_ROOT.parent

org = "phiarchitect"
org_name = "phi ARCHITECT"

repo = "phiarchitect.com"
repo_name = "phiarchitect.com"

setup_globals(org, org_name, repo, repo_name)  # noqa: F405

if "autoapi.extension" in extensions:  # noqa: F405
    extensions.remove("autoapi.extension")  # noqa: F405

# Restrict intersphinx_mapping strictly to local inventories present on disk for warning-free offline builds:
for _key in list(intersphinx_mapping.keys()):  # noqa: F405
    _entry = intersphinx_mapping[_key]  # noqa: F405
    _target = _entry[1] if isinstance(_entry, tuple) and len(_entry) >= 2 else None
    _local_file = _target[0] if isinstance(_target, tuple) and _target else _target
    if not (isinstance(_local_file, str) and Path(_local_file).is_file()):
        intersphinx_mapping.pop(_key, None)  # noqa: F405

for _name, _url, _inv in (
    (
        "fabrica",
        "https://phiarchitect.github.io/fabrica",
        _WORKSPACE_ROOT / "fabrica" / "docs" / "objects.inv",
    ),
    (
        "holonica",
        "https://phiarchitect.github.io/holonica",
        _WORKSPACE_ROOT / "holonica" / "docs" / "objects.inv",
    ),
    (
        "orders",
        "https://phiarchitect.github.io/orders",
        _WORKSPACE_ROOT / "orders" / "docs" / "objects.inv",
    ),
    (
        "vitruvius",
        "https://phiarchitect.github.io/vitruvius",
        _WORKSPACE_ROOT / "vitruvius" / "docs" / "objects.inv",
    ),
    (
        "vignola",
        "https://phiarchitect.github.io/vignola",
        _WORKSPACE_ROOT / "vignola" / "docs" / "objects.inv",
    ),
    (
        "palladio",
        "https://phiarchitect.github.io/palladio",
        _WORKSPACE_ROOT / "palladio" / "docs" / "objects.inv",
    ),
    (
        "geometor",
        "https://geometor.com",
        _PROJECTS_ROOT / "geometor" / "geometor.com" / "docs" / "objects.inv",
    ),
    (
        "photon-orders",
        "https://photon-platform.github.io/orders",
        _PROJECTS_ROOT / "photon-platform" / "orders" / "docs" / "objects.inv",
    ),
    (
        "geometor-orders",
        "https://geometor.github.io/orders",
        _PROJECTS_ROOT / "geometor" / "orders" / "docs" / "objects.inv",
    ),
    (
        "phi-works-orders",
        "https://phi-WORKS.github.io/orders",
        _PROJECTS_ROOT / "phi-WORKS" / "orders" / "docs" / "objects.inv",
    ),
    (
        "harmonic-orders",
        "https://harmonic-resonance.github.io/orders",
        _PROJECTS_ROOT / "harmonic-resonance" / "orders" / "docs" / "objects.inv",
    ),
):
    if _inv.is_file():
        intersphinx_mapping[_name] = (_url, (os.fspath(_inv), None))  # noqa: F405

html_theme = "foundation"
site_title = "phi ARCHITECT"
project = site_title
html_title = site_title
blog_title = site_title
html_favicon = "_static/logo.png"

card_sites = {
    "fabrica": "https://phiarchitect.github.io/fabrica",
    "holonica": "https://phiarchitect.github.io/holonica",
    "orders": "https://phiarchitect.github.io/orders",
}

# Used for canonical URLs and the CNAME file created by sphinx.ext.githubpages
html_baseurl = "https://phiarchitect.com/"
html_base_url = "https://phiarchitect.com/"
blog_baseurl = "https://phiarchitect.com/"
