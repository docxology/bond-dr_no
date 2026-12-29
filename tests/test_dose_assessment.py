"""Real-data tests for :mod:`dr_no.dose_assessment` (external/inhalation/combined dose)."""

from __future__ import annotations

import pytest

from dr_no.dose_assessment import (
    BREATHING_RATE_M3_S,
    GAMMA_CONSTANT_MSV_M2_H_GBQ,
    INHALATION_DCF_SV_BQ,
    combined_dose_rate,
    dose_rate_from_concentration,
    external_dose_rate,
    integrated_dose,
    shielded_external_dose_rate,
    specific_gamma_constant,
)


def test_tables_contain_key_isotopes() -> None:
    for iso in ("Cs-137", "Co-60", "I-131", "Am-241"):
        assert iso in INHALATION_DCF_SV_BQ
        assert iso in GAMMA_CONSTANT_MSV_M2_H_GBQ


def test_specific_gamma_constant_co60() -> None:
    assert specific_gamma_constant("Co-60") == pytest.approx(0.354, rel=1e-9)


def test_specific_gamma_constant_unknown() -> None:
    with pytest.raises(KeyError):
        specific_gamma_constant("Zz-999")


def test_breathing_rate_positive() -> None:
    assert BREATHING_RATE_M3_S > 0


def test_external_dose_rate_one_gbq_metre() -> None:
    rate = external_dose_rate(1.0e9, 0.354, 1.0)
    assert rate == pytest.approx(0.354e-3 / 3600.0, rel=1e-9, abs=0.0)
    assert external_dose_rate(1.0e9, 0.354, 1.0, unit="mSv/h") == pytest.approx(0.354)


def test_external_dose_rate_inverse_square() -> None:
    d1 = external_dose_rate(1.0e9, 0.354, 1.0)
    d2 = external_dose_rate(1.0e9, 0.354, 2.0)
    assert d2 == pytest.approx(d1 / 4.0, rel=1e-9)


def test_external_dose_rate_validation() -> None:
    with pytest.raises(ValueError, match="unit"):
        external_dose_rate(1.0e9, 0.354, 1.0, unit="Sv")  # type: ignore[arg-type]
    with pytest.raises(ValueError):
        external_dose_rate(-1.0, 0.354, 1.0)
    with pytest.raises(ValueError):
        external_dose_rate(1.0e9, -0.1, 1.0)
    with pytest.raises(ValueError):
        external_dose_rate(1.0e9, 0.354, 0.0)
    with pytest.raises(ValueError):
        external_dose_rate(1.0e9, 0.354, -5.0)


def test_shielded_external_dose_rate_full_transmission() -> None:
    shielded = shielded_external_dose_rate(1.0e9, 0.354, 1.0, transmission_factor=1.0)
    assert shielded == pytest.approx(0.354e-3 / 3600.0, rel=1e-9, abs=0.0)


def test_shielded_external_dose_rate_halves() -> None:
    shielded = shielded_external_dose_rate(1.0e9, 0.354, 1.0, transmission_factor=0.5)
    assert shielded == pytest.approx(0.354e-3 / 7200.0, rel=1e-9, abs=0.0)
    reported = shielded_external_dose_rate(1.0e9, 0.354, 1.0, 0.5, unit="mSv/h")
    assert reported == pytest.approx(0.354 * 0.5)


def test_shielded_external_dose_rate_validation() -> None:
    with pytest.raises(ValueError):
        shielded_external_dose_rate(1.0e9, 0.354, 1.0, transmission_factor=-0.1)
    with pytest.raises(ValueError):
        shielded_external_dose_rate(1.0e9, 0.354, 1.0, transmission_factor=1.5)


def test_dose_rate_from_concentration_zero() -> None:
    assert dose_rate_from_concentration(0.0, {"Cs-137": 1.0}) == 0.0


def test_dose_rate_from_concentration_scales() -> None:
    r1 = dose_rate_from_concentration(10.0, {"Cs-137": 1.0})
    r2 = dose_rate_from_concentration(20.0, {"Cs-137": 1.0})
    assert r2 == pytest.approx(2.0 * r1, rel=1e-9)


def test_dose_rate_from_concentration_validation() -> None:
    with pytest.raises(ValueError):
        dose_rate_from_concentration(-1.0, {"Cs-137": 1.0})
    with pytest.raises(ValueError):
        dose_rate_from_concentration(1.0, {})
    with pytest.raises(ValueError):
        dose_rate_from_concentration(1.0, {"Cs-137": 1.0}, breathing_rate_m3_s=0.0)
    with pytest.raises(ValueError):
        dose_rate_from_concentration(1.0, {"Cs-137": 0.0})  # zero total fraction


def test_combined_dose_rate_sums() -> None:
    assert combined_dose_rate(2.0, 3.0) == pytest.approx(5.0)


def test_producer_rates_compose_and_integrate_in_si_units() -> None:
    inhaled = dose_rate_from_concentration(1.0, {"Cs-137": 1.0})
    inhaled_sv = INHALATION_DCF_SV_BQ["Cs-137"] * BREATHING_RATE_M3_S * 3600.0
    external = external_dose_rate(1.0e9, 0.354, 1.0)
    attenuated = shielded_external_dose_rate(1.0e9, 0.354, 1.0, 0.5)
    for rate, expected_sv in ((external, 0.354e-3), (attenuated, 0.177e-3)):
        total = combined_dose_rate(rate, inhaled)
        assert integrated_dose(total, 3600.0) == pytest.approx(expected_sv + inhaled_sv, rel=1e-12)
        assert integrated_dose(rate, 3600.0) == pytest.approx(expected_sv, rel=1e-12)


def test_combined_dose_rate_validation() -> None:
    with pytest.raises(ValueError):
        combined_dose_rate(-1.0, 1.0)
    with pytest.raises(ValueError):
        combined_dose_rate(1.0, -1.0)


def test_integrated_dose() -> None:
    # 1e-9 Sv/s for 3600 s = 3.6e-6 Sv.
    assert integrated_dose(1.0e-9, 3600.0) == pytest.approx(3.6e-6, rel=1e-9)


def test_integrated_dose_validation() -> None:
    with pytest.raises(ValueError):
        integrated_dose(-1.0, 1.0)
    with pytest.raises(ValueError):
        integrated_dose(1.0, -1.0)
