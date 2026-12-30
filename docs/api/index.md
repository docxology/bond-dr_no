# API index — `dr_no` (CRAB KEY, development version 2026.12.29)

Top-level package: `dr_no` (`src/dr_no/__init__.py`). It exports `__version__`,
`FILM = "Dr. No"`, `CODENAME = "CRAB KEY"`, and the public constants, classes,
and functions listed below.

## Configuration and metrics

| Module | Public surface |
| --- | --- |
| [`dr_no.scenario`](../../src/dr_no/scenario.py) | `DEFAULT_CONFIG_PATH`, `DetectorSpec`, `PlumeSpec`, `FacilitySpec`, `DecayProjectionSpec`, `ShieldingProbeSpec`, `DosePropeSpec`, `ThreatSpec`, `MissionScenario`, `load_scenario(config_path=None)` — strict validation of the `mission:` block in `docs/manuscript/config.yaml` |
| [`dr_no.canonical`](../../src/dr_no/canonical.py) | `FINGERPRINT_DIGITS`, `canonical_scenario()`, `scenario_fingerprint()`, `detector_energy_grid()`, `canonical_spectrum()`, `line_intensity()`, `canonical_metrics()` — the single metric pass shared by the adapter and manuscript tokens |

## Domain models

| Module | Public surface |
| --- | --- |
| [`dr_no.isotope_profiles`](../../src/dr_no/isotope_profiles.py) | `IsotopeProfile`, `DetectedPeak`, `Identification`, `isotope_library()`, `library_names()`, `total_gamma_lines()`, `synthesize_spectrum()`, `detect_peaks()`, `match_energy()`, `identify_isotopes()`, `estimate_activity()` |
| [`dr_no.spectrum_processing`](../../src/dr_no/spectrum_processing.py) | `EnergyCalibration`, `PeakArea`, `calibrate_energy()`, `net_peak_area()`, `minimum_detectable_activity()` |
| [`dr_no.decay_chain`](../../src/dr_no/decay_chain.py) | `Nuclide`, `DecayChain`, `decay_constant()`, `activity_from_atoms()`, `atoms_from_activity()`, `activity_fraction_remaining()`, `time_to_fraction()`, `decay_chains()`, `chain_names()`, `lookup_chain()`, `populations_at_t()`, `activities_at_t()`, `transient_equilibrium_ratio()` |
| [`dr_no.shielding`](../../src/dr_no/shielding.py) | `MATERIALS`, `mass_attenuation()`, `linear_attenuation_coefficient()`, `transmission_factor()`, `half_value_layer()`, `tenth_value_layer()`, `required_shield_thickness()` |
| [`dr_no.dose_assessment`](../../src/dr_no/dose_assessment.py) | `BREATHING_RATE_M3_S`, `GAMMA_CONSTANT_MSV_M2_H_GBQ`, `INHALATION_DCF_SV_BQ`, `specific_gamma_constant()`, `dose_rate_from_concentration()`, `external_dose_rate()`, `shielded_external_dose_rate()`, `combined_dose_rate()`, `integrated_dose()` |
| [`dr_no.plume_model`](../../src/dr_no/plume_model.py) | `STABILITY_CLASSES`, `StabilitySpec`, `sigma_y()`, `sigma_z()`, `gaussian_plume_concentration()`, `centerline_concentration()`, `grid_concentration()`, `find_ground_level_max()`, `PlumeResult`, `isopleth_extent()` |
| [`dr_no.island_assessment`](../../src/dr_no/island_assessment.py) | `THREAT_LEVELS`, `DetectedFacility`, `Meteorology`, `IslandAssessment`, `facility_threat_level()`, `containment_recommendation()`, `assess_island()` |

## Protocol, CLI, figures, and manuscript

| Module | Public surface |
| --- | --- |
| [`dr_no.mission`](../../src/dr_no/mission.py) | `MissionProvider` (`film`, `brief`, `recon`, `plan`, `execute`, `debrief`), `GADGETS`, `GADGET_REGISTRY`, `MISSION_REGISTRY` — frozen BOND-API adapter |
| [`dr_no.cli`](../../src/dr_no/cli.py) | `SLUG = "dr_no"`, `run_phase(phase, provider)`, `main(argv=None)` — phases `brief`, `recon`, `plan`, `execute`, `debrief`, `full`, `render` |
| [`dr_no.util_render`](../../src/dr_no/util_render.py) | `render_mission_output(obj)` — deterministic key-sorted text rendering of protocol dataclasses |
| [`dr_no.figures.plots`](../../src/dr_no/figures/plots.py) | `plot_gamma_spectrum()`, `plot_plume_field()`, `plot_decay_curves()`, `render_all()` |
| [`dr_no.manuscript_variables`](../../src/dr_no/manuscript_variables.py) | `load_manuscript_config()`, `generate_variables()`, `resolve_manuscript_tree()` — resolves manuscript tokens and writes the numbered sections to `output/manuscript/` |
| [`scripts/run_mission.py`](../../scripts/run_mission.py) | Thin CLI entry point forwarding phases to `dr_no.cli` |
