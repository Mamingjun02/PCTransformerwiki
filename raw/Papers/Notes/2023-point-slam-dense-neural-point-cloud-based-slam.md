---
title: "Point-SLAM: Dense Neural Point Cloud-based SLAM"
authors:
  - "Erik Sandström"
  - "Yue Li"
  - "Luc Van Gool"
  - "Martin R. Oswald"
year: 2023
venue: "arXiv (Cornell University)"
doi: "10.48550/arxiv.2304.04278"
paper_url: "https://openalex.org/W4364383465"
pdf: "Papers\\PDFs\\2023-point-slam-dense-neural-point-cloud-based-slam.pdf"
tags:
  - paper
---

# Point-SLAM: Dense Neural Point Cloud-based SLAM

- Authors: Erik Sandström, Yue Li, Luc Van Gool, Martin R. Oswald
- Year: 2023
- Venue: arXiv (Cornell University)
- DOI: 10.48550/arxiv.2304.04278
- Imported: 2026-04-08 18:31:49
- PDF: [[Papers/PDFs/2023-point-slam-dense-neural-point-cloud-based-slam.pdf]]

## Abstract

We propose a dense neural simultaneous localization and mapping (SLAM) approach for monocular RGBD input which anchors the features of a neural scene representation in a point cloud that is iteratively generated in an input-dependent data-driven manner. We demonstrate that both tracking and mapping can be performed with the same point-based neural scene representation by minimizing an RGBD-based re-rendering loss. In contrast to recent dense neural SLAM methods which anchor the scene features in a sparse grid, our point-based approach allows dynamically adapting the anchor point density to the information density of the input. This strategy reduces runtime and memory usage in regions with fewer details and dedicates higher point density to resolve fine details. Our approach performs either better or competitive to existing dense neural RGBD SLAM methods in tracking, mapping and rendering accuracy on the Replica, TUM-RGBD and ScanNet datasets. The source code is available at https://github.com/eriksandstroem/Point-SLAM.

## Notes

