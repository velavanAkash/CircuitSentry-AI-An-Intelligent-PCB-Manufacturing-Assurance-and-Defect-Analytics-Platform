"""
CircuitSentry AI
Command-line PCB template inspection utility.

This standalone entry point performs classical computer-vision comparison
between a test PCB image and its defect-free golden template. It highlights
candidate difference regions; it does NOT assign one of the six defect classes.

The trained ML/DL/NLP pipeline remains implemented in CircuitSentry_AI.ipynb.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

import cv2
import numpy as np


PROJECT_ROOT = Path(__file__).resolve().parent
DEFAULT_RESULTS_DIR = PROJECT_ROOT / "Results" / "PCB_Inspection"
SUPPORTED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".tif", ".tiff"}


def validate_image_path(path: str | Path, label: str) -> Path:
    """Validate that a supported image file exists."""
    image_path = Path(path).expanduser().resolve()

    if not image_path.is_file():
        raise FileNotFoundError(f"{label} image not found: {image_path}")

    if image_path.suffix.lower() not in SUPPORTED_EXTENSIONS:
        raise ValueError(
            f"Unsupported {label.lower()} image format: {image_path.suffix}. "
            f"Supported formats: {', '.join(sorted(SUPPORTED_EXTENSIONS))}"
        )

    return image_path


def align_template_orb(
    template_bgr: np.ndarray,
    test_bgr: np.ndarray,
    max_features: int = 1500,
) -> tuple[np.ndarray, bool, int]:
    """Align the golden template to the test image using ORB and RANSAC."""
    template_gray = cv2.cvtColor(template_bgr, cv2.COLOR_BGR2GRAY)
    test_gray = cv2.cvtColor(test_bgr, cv2.COLOR_BGR2GRAY)

    orb = cv2.ORB_create(nfeatures=max_features)
    keypoints_template, descriptors_template = orb.detectAndCompute(
        template_gray, None
    )
    keypoints_test, descriptors_test = orb.detectAndCompute(test_gray, None)

    if (
        descriptors_template is None
        or descriptors_test is None
        or len(keypoints_template) < 4
        or len(keypoints_test) < 4
    ):
        return template_bgr, False, 0

    matcher = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
    matches = sorted(
        matcher.match(descriptors_template, descriptors_test),
        key=lambda match: match.distance,
    )[:250]

    if len(matches) < 8:
        return template_bgr, False, len(matches)

    source_points = np.float32(
        [keypoints_template[m.queryIdx].pt for m in matches]
    ).reshape(-1, 1, 2)
    destination_points = np.float32(
        [keypoints_test[m.trainIdx].pt for m in matches]
    ).reshape(-1, 1, 2)

    homography, inliers = cv2.findHomography(
        source_points, destination_points, cv2.RANSAC, 4.0
    )

    if homography is None:
        return template_bgr, False, len(matches)

    height, width = test_bgr.shape[:2]
    aligned_template = cv2.warpPerspective(
        template_bgr, homography, (width, height)
    )
    inlier_count = int(inliers.sum()) if inliers is not None else 0

    return aligned_template, True, inlier_count


def inspect_pcb_pair(
    test_image_path: str | Path,
    template_image_path: str | Path,
    min_region_area: int = 12,
) -> dict[str, Any]:
    """
    Compare a test PCB image with its golden template.

    The returned regions are candidate visual differences, not confirmed
    defects or class-specific detections.
    """
    test_path = validate_image_path(test_image_path, "Test PCB")
    template_path = validate_image_path(template_image_path, "Golden template")

    test_bgr = cv2.imread(str(test_path), cv2.IMREAD_COLOR)
    template_bgr = cv2.imread(str(template_path), cv2.IMREAD_COLOR)

    if test_bgr is None:
        raise ValueError(f"OpenCV could not decode test image: {test_path}")
    if template_bgr is None:
        raise ValueError(f"OpenCV could not decode template image: {template_path}")

    if template_bgr.shape[:2] != test_bgr.shape[:2]:
        template_bgr = cv2.resize(
            template_bgr,
            (test_bgr.shape[1], test_bgr.shape[0]),
            interpolation=cv2.INTER_AREA,
        )

    aligned_template, registration_success, inliers = align_template_orb(
        template_bgr, test_bgr
    )

    test_gray = cv2.cvtColor(test_bgr, cv2.COLOR_BGR2GRAY)
    template_gray = cv2.cvtColor(aligned_template, cv2.COLOR_BGR2GRAY)

    # Improve local contrast before comparing the two images.
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    test_equalized = clahe.apply(test_gray)
    template_equalized = clahe.apply(template_gray)

    difference = cv2.absdiff(test_equalized, template_equalized)
    blurred_difference = cv2.GaussianBlur(difference, (5, 5), 0)

    _, binary_mask = cv2.threshold(
        blurred_difference,
        0,
        255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU,
    )

    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
    binary_mask = cv2.morphologyEx(
        binary_mask, cv2.MORPH_OPEN, kernel, iterations=1
    )
    binary_mask = cv2.morphologyEx(
        binary_mask, cv2.MORPH_CLOSE, kernel, iterations=2
    )

    component_count, _, stats, centroids = cv2.connectedComponentsWithStats(
        binary_mask, connectivity=8
    )

    regions = []
    for component_index in range(1, component_count):
        x, y, width, height, area = stats[component_index]

        if int(area) < min_region_area:
            continue

        regions.append(
            {
                "x1": int(x),
                "y1": int(y),
                "x2": int(x + width),
                "y2": int(y + height),
                "width": int(width),
                "height": int(height),
                "area": int(area),
                "centroid": [
                    float(centroids[component_index][0]),
                    float(centroids[component_index][1]),
                ],
            }
        )

    regions.sort(key=lambda region: region["area"], reverse=True)

    return {
        "test_image": str(test_path),
        "template_image": str(template_path),
        "registration_success": bool(registration_success),
        "registration_inliers": int(inliers),
        "candidate_region_count": len(regions),
        "regions": regions,
        "note": (
            "Candidate regions represent image differences only. "
            "They are not confirmed defects and are not assigned defect classes."
        ),
        # Keep arrays for output generation; omit them from JSON serialization.
        "_test_bgr": test_bgr,
        "_difference": difference,
        "_binary_mask": binary_mask,
    }


def save_inspection_outputs(
    result: dict[str, Any],
    output_dir: str | Path = DEFAULT_RESULTS_DIR,
) -> tuple[Path, Path]:
    """Save an annotated image and a JSON inspection summary."""
    destination = Path(output_dir).expanduser().resolve()
    destination.mkdir(parents=True, exist_ok=True)

    test_path = Path(result["test_image"])
    annotated = result["_test_bgr"].copy()

    for region in result["regions"]:
        top_left = (region["x1"], region["y1"])
        bottom_right = (region["x2"], region["y2"])
        cv2.rectangle(annotated, top_left, bottom_right, (0, 0, 255), 2)

    image_output = destination / f"{test_path.stem}_candidate_regions.png"
    json_output = destination / f"{test_path.stem}_inspection.json"

    if not cv2.imwrite(str(image_output), annotated):
        raise OSError(f"Could not save annotated image: {image_output}")

    serializable_result = {
        key: value
        for key, value in result.items()
        if not key.startswith("_")
    }
    json_output.write_text(
        json.dumps(serializable_result, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    return image_output, json_output


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Compare a PCB test image with its golden template and "
            "highlight candidate visual differences."
        )
    )
    parser.add_argument(
        "--test",
        required=True,
        help="Path to the test PCB image.",
    )
    parser.add_argument(
        "--template",
        required=True,
        help="Path to the defect-free golden PCB template.",
    )
    parser.add_argument(
        "--output",
        default=str(DEFAULT_RESULTS_DIR),
        help=f"Output directory (default: {DEFAULT_RESULTS_DIR}).",
    )
    parser.add_argument(
        "--min-region-area",
        type=int,
        default=12,
        help="Minimum connected-component area to report (default: 12 pixels).",
    )
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    if args.min_region_area < 1:
        parser.error("--min-region-area must be at least 1")

    try:
        result = inspect_pcb_pair(
            args.test,
            args.template,
            min_region_area=args.min_region_area,
        )
        image_output, json_output = save_inspection_outputs(
            result, args.output
        )

        print("\nCircuitSentry AI — PCB Template Inspection")
        print("-" * 48)
        print(f"Test image:              {result['test_image']}")
        print(f"Golden template:         {result['template_image']}")
        print(f"Template registration:   {'successful' if result['registration_success'] else 'not successful'}")
        print(f"Registration inliers:    {result['registration_inliers']}")
        print(f"Candidate regions:       {result['candidate_region_count']}")
        print(f"Annotated image saved:   {image_output}")
        print(f"Inspection JSON saved:   {json_output}")
        print("\nNote: candidate regions are visual differences, not confirmed defect classes.")
        return 0

    except (FileNotFoundError, ValueError, OSError) as error:
        print(f"Inspection failed: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
