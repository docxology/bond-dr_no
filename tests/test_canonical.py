"""Tests for :mod:`dr_no.canonical` — the single-source-of-truth metrics.

Beyond shape and sanity, this module pins the *binding* between
``docs/manuscript/config.yaml`` and the computed metrics: a scenario edit must move
the numbers. A metrics layer that ignored its config would pass every shape
assertion while silently reporting a scenario nobody declared — which is
exactly the defect this package carried before the scenario loader existed.
"""

from __future__ import annotations

import json
from dataclasses import replace
from pathlib import Path

import numpy as np
import pytest

from dr_no.canonical import (
    _calibration_from_peaks,
    canonical_metrics,
    canonical_scenario,
    canonical_spectrum,
    detector_energy_grid,
    line_intensity,
)
from dr_no.dose_assessment import specific_gamma_constant
from dr_no.island_assessment import THREAT_RANK
from dr_no.isotope_profiles import DetectedPeak, isotope_library
from dr_no.scenario import load_scenario
from dr_no.spectrum_processing import minimum_detectable_activity, net_peak_area

PACKAGE_ROOT = Path(__file__).resolve().parents[1]

_REQUIRED_KEYS = {
    "detected_peaks",
    "identified_isotopes",
    "top_isotope",
    "quantified_line",
    "quantified_line_energy_kev",
    "net_area_quantified",
    "net_area_uncertainty",
    "calibration_gain_kev_per_ch",
    "calibration_r2",
    "mda_bq",
    "decay_chain",
    "decay_elapsed_days",
    "parent_fraction_remaining",
    "hvl_cm",
    "tvl_cm",
    "transmission_shield",
    "external_dose_probe_msv_h",
    "nearest_facility_peak_concentration_bq_m3",
    "island_threat",
    "downwind_extent_m",
    "containment_actions",
    "num_facilities",
    "num_isotopes",
}


def test_metrics_keys_present() -> None:
    assert _REQUIRED_KEYS <= set(canonical_metrics())


def test_metrics_deterministic() -> None:
    assert canonical_metrics() == canonical_metrics()


def test_metrics_physical_sanity() -> None:
    m = canonical_metrics()
    assert m["detected_peaks"] >= 3
    assert "Cs-137" in m["identified_isotopes"]
    assert "Co-60" in m["identified_isotopes"]
    assert m["calibration_r2"] > 0.99
    assert m["mda_bq"] > 0
    assert 0 < m["parent_fraction_remaining"] < 1
    assert m["hvl_cm"] > 0
    assert m["tvl_cm"] > m["hvl_cm"]  # a tenth-value layer is thicker than a half
    assert 0 < m["transmission_shield"] <= 1
    assert m["external_dose_probe_msv_h"] > 0
    assert m["downwind_extent_m"] >= 0
    assert m["num_facilities"] == 2
    assert m["num_isotopes"] == 10
    assert set(m["containment_actions"]) == {"north_dock", "guano_cave"}


def test_external_probe_keeps_reporting_millisieverts_per_hour() -> None:
    scenario = load_scenario()
    probe = scenario.external_dose_probe
    activity_gbq = scenario.source_activities_bq[probe.isotope] / 1.0e9
    expected = specific_gamma_constant(probe.isotope) * activity_gbq / probe.distance_m**2
    assert canonical_metrics(scenario)["external_dose_probe_msv_h"] == pytest.approx(expected)


def test_scenario_json_safe() -> None:
    payload = canonical_scenario()
    # Round-trips through JSON: used as the provenance input hash.
    json.dumps(payload, sort_keys=True)
    assert {"spectrum", "detector", "plume", "facilities"} <= set(payload)


def test_canonical_spectrum_shape() -> None:
    energies, counts = canonical_spectrum()
    assert energies.ndim == 1
    assert energies.size == counts.size == detector_energy_grid().size
    assert counts.min() >= 0
    assert np.all(np.isfinite(counts))


def test_detector_energy_grid_matches_declared_config() -> None:
    scenario = load_scenario()
    grid = detector_energy_grid()
    assert grid.size == scenario.detector.bins
    assert grid.min() == pytest.approx(scenario.detector.energy_min_keV)
    assert grid.max() == pytest.approx(scenario.detector.energy_max_keV)


# --- config -> metrics binding ------------------------------------------------


def test_declared_release_rate_drives_plume_concentration() -> None:
    """Doubling the declared source term doubles the modelled concentration.

    The Gaussian plume is linear in Q, so this is an exact relation — a metrics
    layer reading a stale hardcoded Q would return the identical number twice.
    """
    scenario = load_scenario()
    doubled = replace(
        scenario, plume=replace(scenario.plume, source_Q_bq_s=scenario.plume.source_Q_bq_s * 2.0)
    )
    base = canonical_metrics(scenario)["nearest_facility_peak_concentration_bq_m3"]
    scaled = canonical_metrics(doubled)["nearest_facility_peak_concentration_bq_m3"]
    assert scaled == pytest.approx(2.0 * base, rel=1e-12)


def test_declared_shield_thickness_drives_transmission() -> None:
    """A thicker declared barrier transmits strictly less."""
    scenario = load_scenario()
    thicker = replace(
        scenario,
        shielding_probe=replace(
            scenario.shielding_probe, thickness_cm=scenario.shielding_probe.thickness_cm * 2.0
        ),
    )
    assert (
        canonical_metrics(thicker)["transmission_shield"]
        < canonical_metrics(scenario)["transmission_shield"]
    )


def test_declared_elapsed_time_drives_decay_projection() -> None:
    """Projecting further forward leaves strictly less parent activity."""
    scenario = load_scenario()
    later = replace(
        scenario,
        decay_projection=replace(
            scenario.decay_projection,
            elapsed_days=scenario.decay_projection.elapsed_days * 3.0,
        ),
    )
    assert (
        canonical_metrics(later)["parent_fraction_remaining"]
        < canonical_metrics(scenario)["parent_fraction_remaining"]
    )


def test_declared_detector_bins_drive_the_grid() -> None:
    scenario = load_scenario()
    finer = replace(scenario, detector=replace(scenario.detector, bins=5000))
    assert detector_energy_grid(finer).size == 5000
    assert canonical_spectrum(finer)[1].size == 5000


def test_declared_action_concentration_drives_downwind_extent() -> None:
    """A stricter action threshold pushes the contaminated isopleth further out."""
    scenario = load_scenario()
    stricter = replace(
        scenario, action_concentration_bq_m3=scenario.action_concentration_bq_m3 / 10.0
    )
    assert (
        canonical_metrics(stricter)["downwind_extent_m"]
        > canonical_metrics(scenario)["downwind_extent_m"]
    )


def test_config_file_edit_reaches_the_metrics(tmp_path: Path) -> None:
    """End-to-end: editing the YAML on disk changes the computed metric.

    The in-memory ``replace`` tests above would still pass if the file loader
    were bypassed entirely, so this one goes through a real file.
    """
    original = (PACKAGE_ROOT / "docs/manuscript/config.yaml").read_text(encoding="utf-8")
    assert "wind_speed_m_s: 3.0" in original, "config no longer declares the wind speed as expected"
    edited = tmp_path / "config.yaml"
    edited.write_text(
        original.replace("wind_speed_m_s: 3.0", "wind_speed_m_s: 6.0"), encoding="utf-8"
    )
    faster_wind = load_scenario(edited)
    assert faster_wind.plume.wind_speed_m_s == 6.0
    # Concentration is inversely proportional to wind speed: doubling u halves C.
    base = canonical_metrics()["nearest_facility_peak_concentration_bq_m3"]
    assert canonical_metrics(faster_wind)["nearest_facility_peak_concentration_bq_m3"] == (
        pytest.approx(base / 2.0, rel=1e-12)
    )


def test_nearest_facility_concentration_is_facility_order_independent() -> None:
    """Reordering equivalent facilities must not move the reported transect."""
    scenario = load_scenario()
    reversed_order = replace(scenario, facilities=tuple(reversed(scenario.facilities)))
    base = canonical_metrics(scenario)["nearest_facility_peak_concentration_bq_m3"]
    reordered = canonical_metrics(reversed_order)["nearest_facility_peak_concentration_bq_m3"]
    assert reordered == pytest.approx(base, rel=1e-12)


# --- guards -------------------------------------------------------------------


def test_calibration_raises_when_no_peaks_match() -> None:
    """No usable calibration is an error, not a silent gain of 0.000.

    Peaks matching no declared line must raise rather than emit zeros that would
    render as a plausible-looking calibration in the manuscript.
    """
    energies = detector_energy_grid()
    stray = [DetectedPeak(energy_keV=42.0, net_counts=100.0, snr=9.0)]
    with pytest.raises(ValueError, match="needs >= 2 detected peaks"):
        _calibration_from_peaks(stray, energies, (661.66, 1173.24))


def test_calibration_raises_when_only_one_peak_matches() -> None:
    energies = detector_energy_grid()
    single = [DetectedPeak(energy_keV=661.66, net_counts=100.0, snr=9.0)]
    with pytest.raises(ValueError, match="matched 1"):
        _calibration_from_peaks(single, energies, (661.66, 1173.24))


def test_line_intensity_picks_the_nearest_line() -> None:
    # Co-60's two lines are 1173.24 and 1332.50 keV with distinct intensities.
    assert line_intensity("Co-60", 1173.0) == pytest.approx(0.9985)
    assert line_intensity("Co-60", 1332.0) == pytest.approx(0.9998)


def test_line_intensity_unknown_isotope_raises() -> None:
    with pytest.raises(KeyError):
        line_intensity("Xx-999", 100.0)


def test_metrics_quantified_line_matches_declaration() -> None:
    scenario = load_scenario()
    metrics = canonical_metrics(scenario)
    expected_energy = isotope_library()[scenario.quantified_line].strongest_line()[0]
    assert metrics["quantified_line"] == scenario.quantified_line
    assert metrics["quantified_line_energy_kev"] == pytest.approx(expected_energy)


def test_quantified_line_does_not_depend_on_calibration_lines() -> None:
    """Removing Cs-137 from calibration must still quantify the Cs-137 photon.

    The old code fell back to the nearest calibration line, silently reporting a
    Co-60 net area and MDA under the Cs-137 label.
    """
    scenario = load_scenario()
    co_only = replace(scenario, calibration_lines_keV=(1173.24, 1332.50))
    metrics = canonical_metrics(co_only)
    expected_energy = isotope_library()["Cs-137"].strongest_line()[0]
    assert metrics["quantified_line_energy_kev"] == pytest.approx(expected_energy)
    assert metrics["quantified_line_energy_kev"] not in co_only.calibration_lines_keV
    expected_area = (
        co_only.source_activities_bq["Cs-137"]
        * co_only.detector.acquisition_time_s
        * co_only.detector.detector_efficiency
        * line_intensity("Cs-137", expected_energy)
    )
    assert metrics["net_area_quantified"] == pytest.approx(expected_area, rel=1e-3)


def test_quantified_area_matches_the_analytical_line_area() -> None:
    """The configured Cs-137 net area must equal A * t * efficiency * intensity."""
    scenario = load_scenario()
    metrics = canonical_metrics(scenario)
    expected = (
        scenario.source_activities_bq["Cs-137"]
        * scenario.detector.acquisition_time_s
        * scenario.detector.detector_efficiency
        * line_intensity("Cs-137", metrics["quantified_line_energy_kev"])
    )
    assert metrics["net_area_quantified"] == pytest.approx(expected, rel=1e-3)


def test_canonical_mda_uses_peak_region_background() -> None:
    """The Currie MDA must use the background under the peak, not a distant tail.

    The old code estimated B from the mean of bins above 2500 keV (50 counts),
    understating the MDA relative to the real peak region. The canonical value
    must now reconcile with ``net_peak_area().background_counts``.
    """
    scenario = load_scenario()
    metrics = canonical_metrics(scenario)
    energies, counts = canonical_spectrum(scenario)
    peak_index = int(np.argmin(np.abs(energies - metrics["quantified_line_energy_kev"])))
    area = net_peak_area(energies, counts, peak_index, half_width=5)
    assert area.background_counts > 50.0
    expected = minimum_detectable_activity(
        area.background_counts,
        acquisition_time_s=scenario.detector.acquisition_time_s,
        detector_efficiency=scenario.detector.detector_efficiency,
        gamma_intensity=line_intensity("Cs-137", metrics["quantified_line_energy_kev"]),
    )
    assert metrics["mda_bq"] == pytest.approx(expected, rel=1e-12)


def test_canonical_mda_tracks_peak_width() -> None:
    """A broader detector response covers more background, raising the MDA."""
    scenario = load_scenario()
    broader = replace(
        scenario,
        detector=replace(
            scenario.detector,
            resolution_at_1332_keV=scenario.detector.resolution_at_1332_keV * 1.3,
        ),
    )
    assert canonical_metrics(broader)["mda_bq"] > canonical_metrics(scenario)["mda_bq"]


# --- C3 (round-2, 2026-08-06): threat band edges are scenario, not literals ---
#
# Before the round-2 fix the threat-band edges and shelter threshold were Python
# literals in island_assessment.py, breaching the package's own invariant that
# every scenario number lives in docs/manuscript/config.yaml. They are now declared
# under mission.threat and threaded through canonical_metrics. These tests bind
# them: editing a band edge must move the island posture.


def test_declared_threat_band_edges_drive_island_posture() -> None:
    """Raising the first band edge above north_dock's dose rate drops its band.

    north_dock sits at ~9.6e-11 Sv/s (breached). With the default first edge at
    1e-11 it lands in HIGH; raising that edge above its rate drops the island
    posture to MODERATE — proving the posture is a function of the *declared*
    thresholds, not a fixed constant.
    """
    scenario = load_scenario()
    assert canonical_metrics(scenario)["island_threat"] == "HIGH"
    looser = replace(
        scenario,
        threat=replace(
            scenario.threat,
            band_edges_sv_s=(5.0e-10, 1.0e-9, 1.0e-7, 1.0e-5),
        ),
    )
    assert canonical_metrics(looser)["island_threat"] == "MODERATE"


def test_threat_config_file_edit_reaches_the_posture(tmp_path: Path) -> None:
    """End-to-end: editing mission.threat in the YAML moves the island posture."""
    original = (PACKAGE_ROOT / "docs/manuscript/config.yaml").read_text(encoding="utf-8")
    assert "band_edges_sv_s: [1.0e-11, 1.0e-9, 1.0e-7, 1.0e-5]" in original
    edited = tmp_path / "config.yaml"
    edited.write_text(
        original.replace(
            "band_edges_sv_s: [1.0e-11, 1.0e-9, 1.0e-7, 1.0e-5]",
            "band_edges_sv_s: [5.0e-10, 1.0e-9, 1.0e-7, 1.0e-5]",
        ),
        encoding="utf-8",
    )
    scenario = load_scenario(edited)
    assert scenario.threat.band_edges_sv_s[0] == 5.0e-10
    assert canonical_metrics(scenario)["island_threat"] == "MODERATE"


def test_declared_shelter_threshold_drives_evacuation_recommendation() -> None:
    """The shelter/evacuation threshold is scenario-driven, not a literal."""
    scenario = load_scenario()
    # With the default shelter rate of 1e-9 Sv/s no facility evacuates.
    assert all(
        a != "evacuation" for a in canonical_metrics(scenario)["containment_actions"].values()
    )
    # Lowering the threshold to a hair below north_dock's rate forces evacuation.
    strict = replace(
        scenario,
        threat=replace(scenario.threat, shelter_dose_rate_sv_s=1.0e-11),
    )
    actions = canonical_metrics(strict)["containment_actions"]
    assert actions.get("north_dock") == "evacuation"


def test_facility_threat_level_accepts_config_thresholds() -> None:
    """The unit level respects an explicit threshold tuple."""
    from dr_no.island_assessment import facility_threat_level

    default = facility_threat_level(1e-10, containment="contained")
    raised = facility_threat_level(
        1e-10, containment="contained", dose_thresholds=(5e-10, 1e-9, 1e-7, 1e-5)
    )
    assert THREAT_RANK[raised] < THREAT_RANK[default]
    with pytest.raises(ValueError, match="expected 4 dose thresholds"):
        facility_threat_level(1e-10, dose_thresholds=(1e-9,))
