# Eikonal equation and fastest paths

Computing travel times and fastest paths in a medium where the propagation speed depends on position (like light in a medium with a variable refractive index).

- Solve the eikonal equation |∇φ| = n(x, y) with a **Lax-Friedrichs** time-marching scheme
- Checks on simple cases (constant index: circular level sets), a two-media interface, a bump in the index
- **Ray tracing**: follow −∇φ back to the source with Euler and Heun schemes, using a bilinear interpolation of φ
- Extensions: obstacles and an island map (beach, forest, mountains, river, sea) in `ile.py`

Everything is in [`eikonal.ipynb`](eikonal.ipynb) (written in French).

## Run
```bash
pip install numpy matplotlib jupyter
jupyter notebook eikonal.ipynb
```
