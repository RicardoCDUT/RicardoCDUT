<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/mahoraga-wheel-banner-still.webp">
    <img src="assets/mahoraga-wheel-banner.gif" alt="Mahoraga’s wheel rotating above a city skyline" width="72%">
  </picture>
</p>

<h1 align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/profile-name-still.svg">
    <img src="assets/profile-name.svg" alt="Zhuoran Qiao (Ricardo)" width="460">
  </picture>
</h1>

<p align="center">
  <img src="assets/research-heading.svg" alt="Robotics × Multi-Agent Exploration" width="430">
</p>

<p align="center">
  <strong>M.Sc. in Robotics · National University of Singapore</strong>
</p>

<p align="center">
  <a href="https://github.com/RicardoCDUT/Lunar-exploration"><img src="assets/badges/link-lunar-exploration.svg" alt="Lunar Exploration on GitHub" width="172"></a>
  &nbsp;
  <a href="https://dynamicwam.github.io/"><img src="assets/badges/link-dynamicwam.svg" alt="DynamicWAM project page" width="132"></a>
  &nbsp;
  <a href="mailto:zhuoran.qiao@u.nus.edu"><img src="assets/badges/link-email.svg" alt="Email Zhuoran Qiao" width="80"></a>
</p>

<p align="center">
  <a href="#publications"><img src="assets/badges/nav-publications.png" alt="Publications" width="111"></a>
  &nbsp;
  <a href="#projects"><img src="assets/badges/nav-projects.png" alt="Projects" width="82"></a>
  &nbsp;
  <a href="#activity"><img src="assets/badges/nav-activity.svg" alt="GitHub Activity" width="136"></a>
</p>

## About me

I study how reinforcement learning helps robots decide where to go and what to explore when they can only see part of their environment.

```python
class Ricardo:
    focus = ["multi-agent exploration", "embodied navigation", "robot planning"]
    stack = {
        "learning": ["Python", "PyTorch"],
        "robotics": ["ROS"],
        "simulation": ["Habitat-Sim", "PyBox2D"],
    }
    research_question = "How can robot teams search with limited observations?"
```

<a name="publications"></a>

## Selected publications

### Multi-Agent Off-World Exploration for Sparse Evidence Discovery via Gaussian Belief Mapping and Dual-Domain Coverage

<a href="https://www.ieee-ras.org/event/2026-ieee-rsj-international-conference-on-intelligent-robots-and-systems-iros-61738/"><img src="assets/badges/iros-2026.png" alt="IROS 2026" width="80"></a> &nbsp;<img src="assets/badges/co-first-author.png" alt="Co-first author" width="105"> &nbsp;·&nbsp; Poster<br>Pittsburgh, USA · Sep 27–Oct 1, 2026

Rover teams search for sparse evidence in simulated lunar terrain. Gaussian-process belief maps represent evidence and terrain risk, while the planner allocates coverage inside and outside the area of interest.

[Paper](https://arxiv.org/abs/2603.07650) · [GitHub](https://github.com/RicardoCDUT/Lunar-exploration)

<p>
  <a href="https://github.com/RicardoCDUT/Lunar-exploration/stargazers"><img src="https://img.shields.io/github/stars/RicardoCDUT/Lunar-exploration?style=flat&amp;color=7148ae" alt="Lunar-exploration stars"></a>
  &nbsp;
  <a href="https://github.com/RicardoCDUT/Lunar-exploration/commits/main/"><img src="https://img.shields.io/github/last-commit/RicardoCDUT/Lunar-exploration?style=flat&amp;color=167d72" alt="Lunar-exploration last commit"></a>
</p>

<p align="center">
  <a href="https://arxiv.org/html/2603.07650v1/Photo/method.png"><img src="assets/publications/iros-method.png" alt="Rover observations, Gaussian interest and risk maps, and agent intent form an augmented graph for the planning policy" width="90%"></a><br>
  <sub>Qiao et al., <a href="https://arxiv.org/html/2603.07650v1">Figure 2</a> · <a href="https://creativecommons.org/licenses/by-nc-nd/4.0/">CC BY-NC-ND 4.0</a></sub>
</p>

### DynamicWAM: Dual-Path Motion Conditioning for World–Action Models in Dynamic Manipulation

<a href="https://aaai.org/conference/aaai/aaai-27/"><img src="assets/badges/aaai-2027.png" alt="AAAI 2027" width="81"></a> &nbsp;·&nbsp; Accepted<br>Montréal, Canada · Feb 16–23, 2027

DynamicWAM combines recent optical flow with kinematic cues to help robots account for object motion during manipulation.

[Project](https://dynamicwam.github.io/) · [Paper](https://arxiv.org/abs/2608.00793)

<details>
<summary>Method figure</summary>
<p align="center">
  <a href="https://dynamicwam.github.io/#method"><img src="https://dynamicwam.github.io/assets/figures/architecture.png" alt="DynamicWAM combines history-flow frames and kinematic descriptors for future video prediction and robot action generation" width="100%"></a><br>
  <sub>Architecture figure from <a href="https://dynamicwam.github.io/#method">Lou et al., DynamicWAM project page</a>.</sub>
</p>
</details>

### Adaptive 3D Perception for Small Aerial Targets Under Sparse Sampling via Reinforcement Learning

<a href="https://cvpr.thecvf.com/Conferences/2026"><img src="assets/badges/cvpr-2026.png" alt="CVPR 2026" width="83"></a> &nbsp;·&nbsp; Poster<br>Denver, USA · Jun 3–7, 2026

The method uses reinforcement learning to adapt LiDAR-based detection and tracking as point density changes across observations of small aerial objects.

[CVF Open Access](https://openaccess.thecvf.com/content/CVPR2026/papers/Yuan_Adaptive_3D_Perception_for_Small_Aerial_Targets_Under_Sparse_Sampling_CVPR_2026_paper.pdf)

<details>
<summary>Method overview</summary>
<p align="center">
  <a href="https://openaccess.thecvf.com/content/CVPR2026/papers/Yuan_Adaptive_3D_Perception_for_Small_Aerial_Targets_Under_Sparse_Sampling_CVPR_2026_paper.pdf#page=4"><img src="assets/publications/cvpr-method-overview.png" alt="Sparse LiDAR frames feed 3D perception and produce object tracks. A reinforcement learning policy uses perception feedback to adjust pipeline parameters." width="100%"></a><br>
  <sub>Simplified overview based on <a href="https://openaccess.thecvf.com/content/CVPR2026/papers/Yuan_Adaptive_3D_Perception_for_Small_Aerial_Targets_Under_Sparse_Sampling_CVPR_2026_paper.pdf#page=4">Yuan et al., Figure 3</a>.</sub>
</p>
</details>

### FLEX: A Benchmark for Indoor UAV Exploration Policies

<a href="https://www.carvs-icarcv.org/"><img src="assets/badges/icarcv-2026.png" alt="ICARCV 2026" width="96"></a> &nbsp;·&nbsp; Accepted<br>Ha Long, Vietnam · Nov 14–17, 2026

FLEX compares indoor UAV exploration policies on shared maps and execution conditions using coverage times and revisit patterns.

[Conference program](https://www.carvs-icarcv.org/program#:~:text=FLEX%3A%20A%20Benchmark%20for%20Indoor%20UAV%20Exploration%20Policies)

<details>
<summary>Benchmark figure</summary>
<p align="center">
  <a href="https://snakehaihai.github.io/assets/img/publication_preview/flex-benchmark-5x4.png"><img src="https://snakehaihai.github.io/assets/img/publication_preview/flex-benchmark-5x4.png" alt="FLEX shows indoor map sources, exploration policies, shared execution, coverage evaluation and revisit maps" width="86%"></a><br>
  <sub>Benchmark figure by Zhong et al., from <a href="https://snakehaihai.github.io/assets/img/publication_preview/flex-benchmark-5x4.png">Shenghai Yuan’s publication preview</a>.</sub>
</p>
</details>

<a name="projects"></a>

## Selected projects

<table width="100%">
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/RicardoCDUT/Multi-agent-exploration-under-constrained-FOV/blob/main/video.mp4">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="assets/projects/halo-demo-frame.webp">
          <img src="assets/projects/halo-demo.gif" width="100%" alt="HALO demo of a drone flying through a corridor alongside an updating exploration map">
        </picture>
      </a>
      <h3>HALO · Exploration</h3>
      <p>Hierarchical RL for robot teams with limited fields of view.</p>
      <p><a href="https://github.com/RicardoCDUT/Multi-agent-exploration-under-constrained-FOV">Code ↗</a> &nbsp;·&nbsp; <a href="https://github.com/RicardoCDUT/Multi-agent-exploration-under-constrained-FOV/blob/main/video.mp4">Demo ↗</a></p>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/RicardoCDUT/Dual_Leg_robotic_dog/blob/main/Training_middle.mp4">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="assets/projects/box2d-demo-frame.webp">
          <img src="assets/projects/box2d-demo.gif" width="100%" alt="Box2D demo of the simulated two-legged robot taking repeated steps on uneven terrain">
        </picture>
      </a>
      <h3>Two-legged robotic dog</h3>
      <p>Q-learning for walking over uneven terrain in Box2D.</p>
      <p><a href="https://github.com/RicardoCDUT/Dual_Leg_robotic_dog">Code ↗</a> &nbsp;·&nbsp; <a href="https://github.com/RicardoCDUT/Dual_Leg_robotic_dog/blob/main/Training_middle.mp4">Demo ↗</a></p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://dynamicwam.github.io/assets/videos/real/dwam_circular_ball_success.mp4">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="assets/projects/dynamicwam-real-grasp-still.webp">
          <img src="assets/projects/dynamicwam-real-grasp.gif" width="100%" alt="Real-world DynamicWAM demo of a Franka arm lifting a blue ball from a rotating turntable">
        </picture>
      </a>
      <h3>DynamicWAM · Turntable grasp</h3>
      <p>A Franka arm picks up a moving ball from a rotating turntable.</p>
      <p><a href="https://dynamicwam.github.io/#real-world">Project ↗</a> &nbsp;·&nbsp; <a href="https://dynamicwam.github.io/assets/videos/real/dwam_circular_ball_success.mp4">Demo ↗</a></p>
    </td>
    <td width="50%" valign="top">
      <a href="https://dynamicwam.github.io/assets/videos/real/dwam_compound_cube_plate_success.mp4">
        <picture>
          <source media="(prefers-reduced-motion: reduce)" srcset="assets/projects/dynamicwam-conveyor-grasp-still.webp">
          <img src="assets/projects/dynamicwam-conveyor-grasp.gif" width="100%" alt="Real-world DynamicWAM demo of a Franka arm lifting a cube from a turntable moving along a conveyor">
        </picture>
      </a>
      <h3>DynamicWAM · Conveyor grasp</h3>
      <p>A Franka arm lifts a cube from a turntable traveling on a conveyor.</p>
      <p><a href="https://dynamicwam.github.io/#real-world">Project ↗</a> &nbsp;·&nbsp; <a href="https://dynamicwam.github.io/assets/videos/real/dwam_compound_cube_plate_success.mp4">Demo ↗</a></p>
    </td>
  </tr>
</table>

<sub>DynamicWAM is a co-authored project. Both clips are from the official real-world demos.</sub>

- [**MU-Nav**](https://github.com/RicardoCDUT/MU-NAV) · Multi-agent zero-shot object navigation with shared semantic memory
- [**ME5413 coursework**](https://github.com/RicardoCDUT/ME5413_homework3_code) · Course code and notebooks

## Toolkit

<p>
  <img src="assets/badges/python.png" alt="Python" width="62">
  <img src="assets/badges/pytorch.png" alt="PyTorch" width="68">
  <img src="assets/badges/ros.png" alt="ROS" width="45">
  <img src="assets/badges/habitat-sim.png" alt="Habitat-Sim" width="91">
  <img src="assets/badges/pybox2d.png" alt="PyBox2D" width="74">
  <img src="assets/badges/jupyter.png" alt="Jupyter" width="64">
</p>

<a name="activity"></a>

## GitHub activity

<p align="center">
  <img src="assets/activity/overview.svg" alt="GitHub account overview with stars, public repositories, commits, pull requests, and issues" width="360">
  <img src="assets/activity/languages.svg" alt="Primary programming languages grouped by public repository" width="360">
</p>

<p align="center">
  <img src="assets/activity/trend.svg" alt="Weekly GitHub contributions over the past year" width="97%">
</p>

<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/activity/calendar.svg">
    <source media="(prefers-color-scheme: dark)" srcset="assets/activity/snake-dark.svg">
    <img src="assets/activity/snake.svg" alt="GitHub contribution calendar with a snake animation" width="97%">
  </picture>
</p>
