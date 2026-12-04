---
icon: lucide/history
title: "Changelog"
tags:
    - changelog
    - release notes
---

# Changelog

## v1.3.0 [Unreleased]

- Update API documentation to cover all files
- Added `iter_antenna_channels` to iterate over products with `AntennaInfo`, using swath and polarization filters

### Breaking changes

- Removed the low-level `SwathIDFilter` class from `channel_iteration.py`

## v1.2.0

- Time grid trajectories, add time to ground and ground to time mapping functions
- Expanded and refined the documentation

## v1.1.0

- Update metadata format to include ``TimeGridInfo``

## v1.0.1

- Add `__all__` in ``layout.py``, ``manifest.py`` and ``product_folder.py``
- Add `py.typed` file

## v1.0.0

First public release
