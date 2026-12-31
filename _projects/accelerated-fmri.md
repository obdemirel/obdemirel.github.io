---
layout: page
title: "20-fold accelerated fMRI"
description: Self-supervised, physics-driven deep learning for high-resolution functional MRI
sketch: accelerated-fmri
importance: 2
category: image reconstruction
---

High-resolution whole-brain fMRI needs very fast acquisition, which brings aliasing and noise. Fully sampled reference data are not readily available for training, so we developed a multi-slice, self-supervised reconstruction that learns from the accelerated data alone.

We studied it with 20-fold retrospective and prospective acceleration. It allowed reliable functional mapping at accelerations where conventional reconstruction struggles.

[Paper (Communications Engineering, 2026)](https://doi.org/10.1038/s44172-026-00784-4) · [Code](https://github.com/obdemirel/20fold_fMRI)
