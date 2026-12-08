# === Stage 16: Аномальные значения ===
# Project: SheetMusic
"""SheetMusic: anomaly detection for the numeric 'notes' field.

Simple statistical outlier detection: a note value is flagged as anomalous
when it lies far enough outside the bulk of the data, measured with the
median and the median absolute deviation (MAD). This method is robust to
outliers themselves, so a handful of bad values cannot skew the threshold.
"""

from statistics import median
from typing import Iterable, List, Optional


def median_absolute_deviation(values: Iterable[float]) -> float:
    """Return the median absolute deviation of the given numbers.

    The MAD is the median of the absolute deviations from the median of the
    input. It is small and stable even when the data contains extreme values.
    """
    data = list(values)
    if not data:
        return 0.0
    med = median(data)
    deviations = [abs(value - med) for value in data]
    return median(deviations)


def iqr_multiplier(mad: float) -> float:
    """Scale the MAD into a spread multiplier for the outlier fences.

    A factor of 3.5 is a common choice: points beyond median +/- 3.5 * MAD
    are treated as outliers. The factor is exposed so callers may tune it.
    """
    return 3.5 * mad


def detect_anomalies(values: Iterable[float], factor: float = 3.5) -> List[int]:
    """Return the indices of anomalous values in the input sequence.

    The values are examined with a median/MAD fence. An element at position
    *i* is anomalous when it is lower than median - factor*MAD or higher than
    median + factor*MAD. Empty or single-element inputs never raise.
    """
    data = list(values)
    if len(data) < 4:
        return []
    med = median(data)
    mad = median_absolute_deviation(data)
    lower_fence = med - factor * mad
    upper_fence = med + factor * mad
    return [index for index, value in enumerate(data) if value < lower_fence or value > upper_fence]


def clean_values(values: Iterable[float]) -> List[float]:
    """Return the input with anomalous entries removed, keeping their order.

    Useful for a follow-up pass: after discarding outliers the remaining data
    is more suitable for reporting or for feeding into other analyses.
    """
    data = list(values)
    return [value for index, value in enumerate(data) if index not in detect_anomalies(data)]


def summarize(values: Iterable[float]) -> dict:
    """Return a small report about the distribution and detected outliers.

    The report includes the median, the MAD, the fences, the count of
    anomalies and the indices of the offending positions.
    """
    data = list(values)
    med = median(data)
    mad = median_absolute_deviation(data)
    fences = [med - 3.5 * mad, med + 3.5 * mad]
    anomalies = detect_anomalies(data)
    return {
        "median": med,
        "mad": mad,
        "fences": fences,
        "anomaly_count": len(anomalies),
        "anomaly_indices": anomalies,
    }


if __name__ == "__main__":
    sample = [92, 93, 94, 95, 93, 88, 94, 91, 94, 95, 40, 93, 94, 96, 92]
    report = summarize(sample)
    print("median:", report["median"])
    print("mad:", report["mad"])
    print("fences:", report["fences"])
    print("anomaly_count:", report["anomaly_count"])
    print("anomaly_indices:", report["anomaly_indices"])
