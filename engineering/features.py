import numpy as np
import pandas as pd

from data_engine.preprocessing import UNITS, unit_conversion


def mechanical_power(rpm, torque, rpm_unit="rpm", torque_unit="Nm"):
    if rpm_unit not in UNITS or UNITS[rpm_unit][0] != "Rotational Speed":
        raise ValueError("회전속도 단위가 검증되지 않았습니다.")
    if torque_unit not in UNITS or UNITS[torque_unit][0] != "Torque":
        raise ValueError("토크 단위가 검증되지 않았습니다.")
    rpm_values = pd.Series(rpm).apply(pd.to_numeric, errors="raise").replace([np.inf, -np.inf], np.nan)
    torque_values = pd.Series(torque).apply(pd.to_numeric, errors="raise").replace([np.inf, -np.inf], np.nan)
    if len(rpm_values) != len(torque_values):
        raise ValueError("회전속도와 토크의 관측 대응 수가 다릅니다.")
    valid = rpm_values.notna() & torque_values.notna()
    rpm_base = pd.to_numeric(unit_conversion(rpm_values, rpm_unit, "rpm"), errors="coerce")
    torque_base = pd.to_numeric(unit_conversion(torque_values, torque_unit, "Nm"), errors="coerce")
    power = 2 * np.pi * rpm_base * torque_base / 60
    power[~valid] = np.nan
    return pd.Series(power, index=rpm_values.index, name="mechanical_power_w")


def temperature_difference(temperature_2, temperature_1, temperature_2_unit="K", temperature_1_unit="K"):
    for unit in (temperature_2_unit, temperature_1_unit):
        if unit not in UNITS or UNITS[unit][0] != "Temperature":
            raise ValueError("온도 단위가 검증되지 않았습니다.")
    left = pd.Series(temperature_2).apply(pd.to_numeric, errors="raise")
    right = pd.Series(temperature_1).apply(pd.to_numeric, errors="raise")
    if len(left) != len(right):
        raise ValueError("두 온도의 관측 대응 수가 다릅니다.")
    left_k = unit_conversion(left, temperature_2_unit, "K")
    right_k = unit_conversion(right, temperature_1_unit, "K")
    return pd.Series(left_k - right_k, index=left.index, name="temperature_difference_k")


def shaft_frequency(rpm, rpm_unit="rpm"):
    if rpm_unit not in UNITS or UNITS[rpm_unit][0] != "Rotational Speed":
        raise ValueError("회전속도 단위가 검증되지 않았습니다.")
    values = pd.Series(rpm).apply(pd.to_numeric, errors="raise").replace([np.inf, -np.inf], np.nan)
    rpm_base = unit_conversion(values, rpm_unit, "rpm")
    return pd.Series(rpm_base / 60, index=values.index, name="shaft_frequency_hz")
