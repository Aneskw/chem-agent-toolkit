#!/usr/bin/env python3
"""Dependency-free diagnostic analysis for chromatographic time-signal exports.

The script accepts long-form CSV/TSV data with time/signal columns or wide-form
data with one time column and one signal column per trace. It writes immutable-
source-friendly processed tables, peak metrics, an audit JSON file, and SVG plots.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import statistics
import sys
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


TIME_NAMES = ("time", "retention_time", "rt", "minutes", "minute", "seconds", "second")
SIGNAL_NAMES = ("signal", "response", "intensity", "absorbance", "counts", "abundance")
SAMPLE_NAMES = ("sample_id", "sample", "sample_name", "trace")
CHANNEL_NAMES = ("channel", "detector", "wavelength", "transition", "ion")
PALETTE = ("#1769aa", "#d1495b", "#2a9d8f", "#f4a261", "#6a4c93", "#4f772d")


@dataclass
class Trace:
    sample_id: str
    channel: str
    time: list[float]
    raw: list[float]
    baseline: list[float]
    corrected: list[float]
    smoothed: list[float]


@dataclass
class Peak:
    sample_id: str
    channel: str
    peak_id: int
    retention_time: float
    start_time: float
    end_time: float
    height: float
    area: float
    area_percent: float
    fwhm: float | None
    apex_index: int
    start_index: int
    end_index: int


def normalize_name(value: str) -> str:
    return "_".join(value.strip().lower().replace("-", " ").split())


def parse_number(value: str | None) -> float:
    if value is None:
        raise ValueError("missing value")
    text = value.strip()
    if "," in text and "." not in text and text.count(",") == 1:
        text = text.replace(",", ".")
    result = float(text)
    if not math.isfinite(result):
        raise ValueError("non-finite value")
    return result


def find_header(fieldnames: list[str], requested: str | None, aliases: Iterable[str]) -> str | None:
    normalized = {normalize_name(name): name for name in fieldnames}
    if requested:
        return normalized.get(normalize_name(requested))
    for alias in aliases:
        if alias in normalized:
            return normalized[alias]
    return None


def sniff_delimiter(path: Path, delimiter: str | None) -> str:
    if delimiter:
        return {"comma": ",", "tab": "\t", "semicolon": ";"}[delimiter]
    sample = path.read_text(encoding="utf-8-sig", errors="replace")[:8192]
    try:
        return csv.Sniffer().sniff(sample, delimiters=",\t;").delimiter
    except csv.Error:
        return ","


def load_traces(path: Path, args: argparse.Namespace) -> tuple[list[tuple[str, str, list[float], list[float]]], list[str], dict]:
    warnings: list[str] = []
    delimiter = sniff_delimiter(path, args.delimiter)
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle, delimiter=delimiter)
        if not reader.fieldnames:
            raise ValueError("input has no header row")
        reader.fieldnames = [name.strip() for name in reader.fieldnames]
        fieldnames = reader.fieldnames
        time_col = find_header(fieldnames, args.time_column, TIME_NAMES)
        signal_col = find_header(fieldnames, args.signal_column, SIGNAL_NAMES)
        sample_col = find_header(fieldnames, args.sample_column, SAMPLE_NAMES)
        channel_col = find_header(fieldnames, args.channel_column, CHANNEL_NAMES)
        if not time_col:
            raise ValueError(f"time column not found; available columns: {fieldnames}")
        rows = list(reader)

    groups: dict[tuple[str, str], list[tuple[float, float]]] = defaultdict(list)
    dropped = 0
    mode = "long" if signal_col else "wide"
    if signal_col:
        for row in rows:
            try:
                time = parse_number(row.get(time_col, ""))
                signal = parse_number(row.get(signal_col, ""))
            except (TypeError, ValueError):
                dropped += 1
                continue
            sample = (row.get(sample_col, "") if sample_col else "") or path.stem
            channel = (row.get(channel_col, "") if channel_col else "") or signal_col
            groups[(sample.strip(), channel.strip())].append((time, signal))
    else:
        excluded = {time_col}
        if sample_col:
            excluded.add(sample_col)
        if channel_col:
            excluded.add(channel_col)
        candidates = [name for name in fieldnames if name not in excluded]
        if not candidates:
            raise ValueError("signal column not found and no wide-form trace columns remain")
        for row in rows:
            try:
                time = parse_number(row.get(time_col, ""))
            except (TypeError, ValueError):
                dropped += 1
                continue
            for name in candidates:
                try:
                    signal = parse_number(row.get(name, ""))
                except (TypeError, ValueError):
                    continue
                groups[(name.strip(), "signal")].append((time, signal))

    if dropped:
        warnings.append(f"dropped {dropped} row(s) with missing or non-numeric time/signal")
    traces: list[tuple[str, str, list[float], list[float]]] = []
    for (sample, channel), pairs in sorted(groups.items()):
        by_time: dict[float, list[float]] = defaultdict(list)
        for time, signal in pairs:
            by_time[time].append(signal)
        duplicate_count = sum(len(values) - 1 for values in by_time.values())
        if duplicate_count:
            warnings.append(
                f"{sample}/{channel}: averaged {duplicate_count} duplicate time point(s)"
            )
        ordered = sorted((time, statistics.fmean(values)) for time, values in by_time.items())
        if len(ordered) < 5:
            warnings.append(f"{sample}/{channel}: fewer than 5 usable points; skipped")
            continue
        traces.append((sample, channel, [x for x, _ in ordered], [y for _, y in ordered]))
    if not traces:
        raise ValueError("no trace has at least 5 valid numeric points")
    metadata = {
        "input_mode": mode,
        "delimiter": delimiter,
        "time_column": time_col,
        "signal_column": signal_col,
        "sample_column": sample_col,
        "channel_column": channel_col,
    }
    return traces, warnings, metadata


def odd_window(requested: int, length: int) -> int:
    value = max(1, min(requested, length if length % 2 else length - 1))
    return value if value % 2 else max(1, value - 1)


def moving_average(values: list[float], window: int) -> list[float]:
    window = odd_window(window, len(values))
    radius = window // 2
    prefix = [0.0]
    for value in values:
        prefix.append(prefix[-1] + value)
    result = []
    for index in range(len(values)):
        left = max(0, index - radius)
        right = min(len(values), index + radius + 1)
        result.append((prefix[right] - prefix[left]) / (right - left))
    return result


def moving_minimum(values: list[float], window: int) -> list[float]:
    window = odd_window(window, len(values))
    radius = window // 2
    return [
        min(values[max(0, index - radius) : min(len(values), index + radius + 1)])
        for index in range(len(values))
    ]


def estimate_baseline(values: list[float], window: int, enabled: bool) -> list[float]:
    if not enabled:
        return [0.0] * len(values)
    local_min = moving_minimum(values, window)
    return moving_average(local_min, window)


def robust_noise(values: list[float]) -> float:
    if len(values) < 3:
        return 0.0
    differences = [values[index] - values[index - 1] for index in range(1, len(values))]
    median = statistics.median(differences)
    mad = statistics.median(abs(value - median) for value in differences)
    return mad / (0.67448975 * math.sqrt(2)) if mad else statistics.pstdev(differences) / math.sqrt(2)


def trapezoid(time: list[float], values: list[float], start: int, end: int) -> float:
    return sum(
        (time[index + 1] - time[index]) * (values[index + 1] + values[index]) / 2
        for index in range(start, end)
    )


def interpolate_crossing(x1: float, y1: float, x2: float, y2: float, target: float) -> float:
    if y2 == y1:
        return (x1 + x2) / 2
    fraction = (target - y1) / (y2 - y1)
    return x1 + fraction * (x2 - x1)


def peak_fwhm(time: list[float], values: list[float], apex: int, start: int, end: int) -> float | None:
    half = values[apex] / 2
    left_cross = None
    for index in range(apex, start, -1):
        if values[index - 1] <= half <= values[index]:
            left_cross = interpolate_crossing(
                time[index - 1], values[index - 1], time[index], values[index], half
            )
            break
    right_cross = None
    for index in range(apex, end):
        if values[index] >= half >= values[index + 1]:
            right_cross = interpolate_crossing(
                time[index], values[index], time[index + 1], values[index + 1], half
            )
            break
    if left_cross is None or right_cross is None:
        return None
    return right_cross - left_cross


def select_apices(time: list[float], values: list[float], threshold: float, min_distance: float) -> list[int]:
    candidates = [
        index
        for index in range(1, len(values) - 1)
        if values[index] > threshold
        and values[index] >= values[index - 1]
        and values[index] > values[index + 1]
    ]
    selected: list[int] = []
    for index in sorted(candidates, key=lambda item: values[item], reverse=True):
        if all(abs(time[index] - time[other]) >= min_distance for other in selected):
            selected.append(index)
    return sorted(selected)


def find_peaks(
    trace: Trace,
    sigma: float,
    min_relative_height: float,
    min_distance: float,
) -> tuple[list[Peak], float]:
    noise = robust_noise(trace.smoothed)
    threshold = max(0.0, sigma * noise, min_relative_height * max(trace.smoothed))
    apices = select_apices(trace.time, trace.smoothed, threshold, min_distance)
    provisional: list[Peak] = []
    for order, apex in enumerate(apices):
        outer_left = 0 if order == 0 else apices[order - 1]
        outer_right = len(trace.time) - 1 if order == len(apices) - 1 else apices[order + 1]
        left = min(range(outer_left, apex + 1), key=trace.smoothed.__getitem__)
        right = min(range(apex, outer_right + 1), key=trace.smoothed.__getitem__)
        cutoff = max(threshold * 0.5, trace.smoothed[apex] * 0.01)
        while left < apex and trace.smoothed[left] < cutoff:
            left += 1
        while right > apex and trace.smoothed[right] < cutoff:
            right -= 1
        if right <= left:
            continue
        area = max(0.0, trapezoid(trace.time, trace.corrected, left, right))
        provisional.append(
            Peak(
                sample_id=trace.sample_id,
                channel=trace.channel,
                peak_id=len(provisional) + 1,
                retention_time=trace.time[apex],
                start_time=trace.time[left],
                end_time=trace.time[right],
                height=trace.corrected[apex],
                area=area,
                area_percent=0.0,
                fwhm=peak_fwhm(trace.time, trace.smoothed, apex, left, right),
                apex_index=apex,
                start_index=left,
                end_index=right,
            )
        )
    total_area = sum(peak.area for peak in provisional)
    if total_area > 0:
        for peak in provisional:
            peak.area_percent = 100 * peak.area / total_area
    return provisional, noise


def prepare_traces(raw_traces, args: argparse.Namespace) -> tuple[list[Trace], list[Peak], list[dict]]:
    traces: list[Trace] = []
    all_peaks: list[Peak] = []
    diagnostics: list[dict] = []
    for sample, channel, time, raw in raw_traces:
        baseline = estimate_baseline(raw, args.baseline_window, not args.no_baseline)
        corrected = [max(0.0, value - base) for value, base in zip(raw, baseline)]
        smoothed = moving_average(corrected, args.smooth_window)
        trace = Trace(sample, channel, time, raw, baseline, corrected, smoothed)
        span = time[-1] - time[0]
        min_distance = args.min_distance if args.min_distance is not None else span / 100
        peaks, noise = find_peaks(
            trace,
            args.threshold_sigma,
            args.min_relative_height,
            min_distance,
        )
        traces.append(trace)
        all_peaks.extend(peaks)
        diagnostics.append(
            {
                "sample_id": sample,
                "channel": channel,
                "points": len(time),
                "time_start": time[0],
                "time_end": time[-1],
                "noise_estimate": noise,
                "detected_peaks": len(peaks),
            }
        )
    return traces, all_peaks, diagnostics


def write_processed(path: Path, traces: list[Trace]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(("sample_id", "channel", "time", "raw_signal", "baseline", "corrected_signal", "smoothed_signal"))
        for trace in traces:
            for row in zip(trace.time, trace.raw, trace.baseline, trace.corrected, trace.smoothed):
                writer.writerow((trace.sample_id, trace.channel, *row))


def write_peaks(path: Path, peaks: list[Peak]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        fields = (
            "sample_id", "channel", "peak_id", "retention_time", "start_time",
            "end_time", "height", "area", "area_percent", "fwhm",
        )
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for peak in peaks:
            writer.writerow({field: getattr(peak, field) for field in fields})


def xml_escape(value: object) -> str:
    return (
        str(value).replace("&", "&amp;").replace("<", "&lt;")
        .replace(">", "&gt;").replace('"', "&quot;")
    )


def write_svg(path: Path, traces: list[Trace], peaks: list[Peak], normalized: bool) -> None:
    width, height = 1200, 720
    left, right, top, bottom = 90, 25, 45, 75
    plot_w, plot_h = width - left - right, height - top - bottom
    x_min = min(trace.time[0] for trace in traces)
    x_max = max(trace.time[-1] for trace in traces)
    series = []
    for trace in traces:
        values = trace.corrected if normalized else trace.raw
        if normalized:
            maximum = max(values) or 1.0
            values = [value / maximum for value in values]
        series.append((trace, values))
    y_min = min(min(values) for _, values in series)
    y_max = max(max(values) for _, values in series)
    if y_max == y_min:
        y_max = y_min + 1

    def sx(value: float) -> float:
        return left + (value - x_min) / (x_max - x_min or 1) * plot_w

    def sy(value: float) -> float:
        return top + (y_max - value) / (y_max - y_min) * plot_h

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<rect width="100%" height="100%" fill="white"/>',
        f'<text x="{left}" y="27" font-family="Arial" font-size="20" font-weight="bold">'
        f'{"Baseline-corrected normalized chromatograms" if normalized else "Raw chromatograms"}</text>',
        f'<line x1="{left}" y1="{top + plot_h}" x2="{left + plot_w}" y2="{top + plot_h}" stroke="#222"/>',
        f'<line x1="{left}" y1="{top}" x2="{left}" y2="{top + plot_h}" stroke="#222"/>',
    ]
    for tick in range(6):
        x_value = x_min + tick * (x_max - x_min) / 5
        x_pos = sx(x_value)
        parts.append(f'<line x1="{x_pos:.1f}" y1="{top + plot_h}" x2="{x_pos:.1f}" y2="{top + plot_h + 6}" stroke="#222"/>')
        parts.append(f'<text x="{x_pos:.1f}" y="{top + plot_h + 25}" text-anchor="middle" font-family="Arial" font-size="12">{x_value:.4g}</text>')
    parts.append(f'<text x="{left + plot_w / 2:.1f}" y="{height - 20}" text-anchor="middle" font-family="Arial" font-size="14">Time (input units)</text>')
    parts.append(f'<text x="22" y="{top + plot_h / 2:.1f}" transform="rotate(-90 22 {top + plot_h / 2:.1f})" text-anchor="middle" font-family="Arial" font-size="14">{"Normalized response" if normalized else "Signal (input units)"}</text>')

    peak_lookup = defaultdict(list)
    for peak in peaks:
        peak_lookup[(peak.sample_id, peak.channel)].append(peak)
    for index, (trace, values) in enumerate(series):
        color = PALETTE[index % len(PALETTE)]
        points = " ".join(f"{sx(x):.2f},{sy(y):.2f}" for x, y in zip(trace.time, values))
        parts.append(f'<polyline points="{points}" fill="none" stroke="{color}" stroke-width="1.5"/>')
        label_y = top + 18 * index
        parts.append(f'<line x1="{width - 235}" y1="{label_y}" x2="{width - 205}" y2="{label_y}" stroke="{color}" stroke-width="2"/>')
        parts.append(f'<text x="{width - 198}" y="{label_y + 4}" font-family="Arial" font-size="11">{xml_escape(trace.sample_id)} / {xml_escape(trace.channel)}</text>')
        if normalized:
            maximum = max(trace.corrected) or 1.0
            for peak in peak_lookup[(trace.sample_id, trace.channel)]:
                x_pos = sx(peak.retention_time)
                y_pos = sy(trace.corrected[peak.apex_index] / maximum)
                parts.append(f'<circle cx="{x_pos:.2f}" cy="{y_pos:.2f}" r="3" fill="{color}"/>')
                parts.append(f'<text x="{x_pos + 4:.2f}" y="{y_pos - 5:.2f}" font-family="Arial" font-size="9">{peak.retention_time:.4g}</text>')
    parts.append("</svg>")
    path.write_text("\n".join(parts), encoding="utf-8")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="CSV or TSV time-signal export")
    parser.add_argument("--output-dir", type=Path, required=True, help="new output directory")
    parser.add_argument("--time-column")
    parser.add_argument("--signal-column")
    parser.add_argument("--sample-column")
    parser.add_argument("--channel-column")
    parser.add_argument("--delimiter", choices=("comma", "tab", "semicolon"))
    parser.add_argument("--baseline-window", type=int, default=31)
    parser.add_argument("--smooth-window", type=int, default=5)
    parser.add_argument("--threshold-sigma", type=float, default=5.0)
    parser.add_argument(
        "--min-relative-height",
        type=float,
        default=0.005,
        help="minimum peak height as a fraction of the trace maximum",
    )
    parser.add_argument("--min-distance", type=float)
    parser.add_argument("--no-baseline", action="store_true")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.baseline_window < 1 or args.smooth_window < 1:
        print("ERROR: processing windows must be positive integers", file=sys.stderr)
        return 2
    if args.threshold_sigma < 0 or args.min_relative_height < 0:
        print("ERROR: peak thresholds must be non-negative", file=sys.stderr)
        return 2
    if args.min_distance is not None and args.min_distance < 0:
        print("ERROR: minimum peak distance must be non-negative", file=sys.stderr)
        return 2
    if not args.input.is_file():
        print(f"ERROR: input file not found: {args.input}", file=sys.stderr)
        return 2
    if args.output_dir.exists():
        if not args.output_dir.is_dir() or any(args.output_dir.iterdir()):
            print(
                f"ERROR: output directory must be absent or empty: {args.output_dir}",
                file=sys.stderr,
            )
            return 2
    args.output_dir.mkdir(parents=True, exist_ok=True)
    try:
        raw_traces, warnings, metadata = load_traces(args.input, args)
        traces, peaks, diagnostics = prepare_traces(raw_traces, args)
        write_processed(args.output_dir / "processed_traces.csv", traces)
        write_peaks(args.output_dir / "detected_peaks.csv", peaks)
        write_svg(args.output_dir / "chromatograms_raw.svg", traces, peaks, normalized=False)
        write_svg(args.output_dir / "chromatograms_normalized.svg", traces, peaks, normalized=True)
        audit = {
            "source_file": str(args.input.resolve()),
            "input": metadata,
            "parameters": {
                "baseline": "none" if args.no_baseline else "smoothed moving-minimum envelope",
                "baseline_window_points": args.baseline_window,
                "smoothing": "moving average",
                "smooth_window_points": args.smooth_window,
                "peak_threshold_sigma": args.threshold_sigma,
                "minimum_relative_peak_height": args.min_relative_height,
                "minimum_peak_distance_input_units": args.min_distance,
            },
            "warnings": warnings,
            "traces": diagnostics,
            "outputs": [
                "processed_traces.csv", "detected_peaks.csv",
                "chromatograms_raw.svg", "chromatograms_normalized.svg",
            ],
            "interpretation_limit": (
                "Diagnostic automatic integration; review baseline, peak boundaries, "
                "co-elution, detector response, blanks, standards and method suitability."
            ),
        }
        (args.output_dir / "analysis_audit.json").write_text(
            json.dumps(audit, ensure_ascii=False, indent=2), encoding="utf-8"
        )
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print(
        f"Analyzed {len(traces)} trace(s), detected {len(peaks)} peak(s), "
        f"wrote {args.output_dir}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
