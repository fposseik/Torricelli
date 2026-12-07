# Torricelli – TODO

Tasks to implement step by step, in the suggested order. Several depend on earlier ones.

## Phase 0 – Foundation (before any new features)

1. **Get Torricelli running on the newer Python version.**
   - ✅ Ported to Python 3.14 and PySide6 (see `requirements.txt`); both example data sets reproduce the manual's results.
   - Remove the 2026 debug prints and the `matplotlib` `plt` leftovers in the reflectivity code.
   - The PNG pictures of the fits are not saved: the `pyqtgraph` exporter is created but `export()` is never called.
2. **Automated regression test from the two example data sets.** A script that runs the theory calculation and both fits without the GUI and compares the results with the manual's values (F_c = 0.871 / P_c = 0.688 for SiC, 0.861 / 0.524 for hBN). It covers the CLAUDE.md rule, and every later step can be checked against it.
3. **A more robust fix for the phase kink**, for example detecting π jumps systematically (`np.unwrap` or similar) instead of the branch and critical-point logic. The test from step 2 shows straight away whether it changes the results.
4. **Equation references in comments.** Start with the physics (structure factor, η, reflectivity, phase, DW, the yield equation), then keep it as a rule for all new code (could go into CLAUDE.md).
5. **QSettings for the GUI state**, replacing `imports/user_settings`.

## Phase 1 – Data and settings

6. **Internal data model.** A dictionary per data set holding raw data, fit parameters, fit curves, metadata and the Torricelli analysis parameters is a good start. A `dataclass` with a fixed structure may be worth discussing: it catches typos in keys and maps cleanly onto HDF5 groups.
7. **Decide file by file which inputs and outputs move to HDF5.** This follows from step 6: one HDF5 file per data set or measurement could mirror the data model directly. ASCII exports can stay for plotting in other programs.

## Phase 2 – GUI

8. **Reorganize the GUI for a better overview.** Per CLAUDE.md, only enable controls once their prerequisites are met. Easier after step 6, because the GUI then just shows the data model.
9. **Move the plotted data points and their list (the Argand part) to a separate window.**
10. **Add the i09 DataBrowser**, probably as its own window that passes the chosen data set into the data model.

## Phase 3 – XPS fitting

11. **XPS fitting with lmfit inside Torricelli**, replacing CasaXPS. Do all spectra of a measurement as one global fit: one `Parameters` object over all spectra, with shared parameters such as the FWHM of peak i, linked by `expr` or as a single shared parameter. Also covers background types (Shirley, linear) and peak shapes (Voigt, Doniach–Šunjić).
12. **See the Argand diagram change live while adjusting XPS fit parameters.**
13. **Later:** make maximizing the coherent fraction part of the XPS fit optimization.

## Other open points

- The manual's installation section still mentions Python 3.7 and `pip install torricelli`, and the 2026 phase calculation isn't documented yet.
