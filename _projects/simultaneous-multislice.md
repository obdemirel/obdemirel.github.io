---
layout: page
title: "Simultaneous multi-slice cardiac MRI"
description: ROCK-SPIRiT, SMS-COOKIE and SIIM for imaging several slices at once
sketch: simultaneous-multislice
importance: 3
category: image reconstruction
---

Simultaneous multi-slice (SMS) imaging acquires several slices at once, at the cost of noise and leakage between slices. My doctoral work at the University of Minnesota produced three open-source methods to address this:

- **ROCK-SPIRiT** reduces noise and inter-slice leakage in cine MRI. [Paper](https://doi.org/10.1002/mrm.28680) · [Code](https://github.com/obdemirel/ROCK_SPIRiT)
- **SMS-COOKIE** lowers spatial variability in myocardial T1 mapping. [Paper](https://doi.org/10.1371/journal.pone.0283972) · [Code](https://github.com/obdemirel/SMS_COOKIE)
- **SIIM** builds signal intensity changes into the encoding operator, so deep learning reconstruction generalizes across the time frames of perfusion MRI. [Paper](https://doi.org/10.1002/mrm.29453) · [Code](https://github.com/obdemirel/SIIM)
