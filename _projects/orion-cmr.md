---
layout: page
title: "ORION-CMR"
description: An on-scanner foundation model that takes a cardiac MRI exam from images to a draft report in about 90 seconds
img: assets/img/orion_cmr_pipeline.svg
importance: 1
category: cardiac AI
---

**ORION-CMR** (On-scanner Reporting with Integrated fOundatioN Model) is a foundation model for cardiovascular magnetic resonance (CMR) that runs on the MRI scanner itself. One pretrained encoder handles the whole reading workflow: recognizing each series, measuring ventricular function, detecting late gadolinium enhancement (LGE), classifying disease, and drafting the report.

[Read the preprint on arXiv](https://arxiv.org/abs/2609.23950)

{% include figure.liquid loading="eager" path="assets/img/orion_cmr_pipeline.svg" alt="ORION-CMR pipeline: MRI series pass through a shared encoder to four analysis tasks, then a structured representation, then a local language model that writes the report" class="img-fluid rounded" %}

## Why it matters

CMR is the reference standard for measuring cardiac structure and function, but it is underused because acquisition, post-processing and interpretation are complex. Most AI tools solve one step at a time. ORION-CMR joins the steps into a single workflow at the point of acquisition.

## How it works

- **Pretraining:** a vision transformer learned from 12,896,733 images in 9,258 multi-vendor studies, using self-supervision and no manual labels.
- **Analysis:** lightweight task models use the frozen encoder to classify sequences, segment the ventricles, detect LGE and classify disease.
- **Reporting:** a locally hosted language model writes the report from structured measurements and findings. It does not interpret the images, which limits the room for unsupported statements.
- **Deployment:** everything runs on a Philips 1.5T scanner with a GPU, with no external network communication, and the report is exported as a DICOM series.

## Results

| Task | Data | ORION-CMR |
| :--- | :--- | :--- |
| Normal vs. abnormal | 68 clinical subjects | AUC 0.96 |
| Multiclass disease classification | 68 clinical subjects | AUC 0.88 |
| Sequence classification | Clinical cohort | 99.2% accuracy |
| Infarct classification | EMIDEC benchmark | 93.0% accuracy |
| Scar segmentation | EMIDEC benchmark | Dice 0.80 |
| Report agreement with expert interpretation | 68 generated reports, 3 readers | 81.4% concordant |

The clinical validation is from a single center and is relatively small, so larger multi-institutional studies are the next step. ORION-CMR is described in a preprint that has not yet been peer reviewed.

## Reference

O. B. Demirel, K. K. Horst, A. Perazzolo, et al. "ORION-CMR: On-scanner Reporting with Integrated Foundation Model for End-to-End Cardiac MRI Analysis and Interpretation." [arXiv:2609.23950](https://arxiv.org/abs/2609.23950), 2026.
