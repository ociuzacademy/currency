from pathlib import Path

import cv2
import numpy as np
from skimage.metrics import structural_similarity as ssim


# ============================================================
# PATHS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent
DATASET_DIR = BASE_DIR / "Dataset"

FEATURE_DATASET_500 = DATASET_DIR / "500_Features Dataset"
FEATURE_DATASET_2000 = DATASET_DIR / "2000_Features Dataset"


# ============================================================
# COMMON SETTINGS
# ============================================================

NUMBER_OF_FEATURES = 7
NUMBER_OF_TEMPLATES = 6


# ============================================================
# ₹500 CONFIGURATION
# ============================================================

IMAGE_WIDTH_500 = 1167
IMAGE_HEIGHT_500 = 519

SEARCH_AREA_LIST_500 = [
    [200, 300, 200, 370],
    [1050, 1500, 300, 450],
    [100, 450, 20, 120],
    [690, 1050, 20, 120],
    [820, 1050, 350, 430],
    [700, 810, 330, 430],
    [400, 650, 0, 100],
]

FEATURE_AREA_LIMITS_LIST_500 = [
    [12000, 17000],
    [10000, 18000],
    [20000, 30000],
    [24000, 36000],
    [15000, 25000],
    [7000, 13000],
    [11000, 18000],
]

MIN_SSIM_SCORE_LIST_500 = [
    0.40,
    0.40,
    0.50,
    0.40,
    0.50,
    0.45,
    0.50,
]


# ============================================================
# ₹2000 CONFIGURATION
# ============================================================
#
# The available pasted code did not contain the original
# notebook's Feature 1-7 configuration for ₹2000.
#
# Therefore this integration uses the actual
# "2000_Features Dataset/Feature 1..7" folders and performs
# ORB + homography + SSIM matching over the complete note.
#
# This fixes the missing test_features_2000_1_to_7 function.
# If the original notebook provides exact search areas,
# feature-area limits, or thresholds, replace these values
# with those original values.
# ============================================================

IMAGE_WIDTH_2000 = 1165
IMAGE_HEIGHT_2000 = 455

MIN_SSIM_SCORE_LIST_2000 = [
    0.40,
    0.40,
    0.50,
    0.40,
    0.50,
    0.45,
    0.50,
]


# ============================================================
# IMAGE LOADING
# ============================================================

def load_image(image_source):
    """
    Load an image from:
        - file path
        - Django UploadedFile
        - bytes
        - OpenCV numpy array
    """

    if isinstance(image_source, np.ndarray):

        image = image_source.copy()

    elif isinstance(image_source, (str, Path)):

        image = cv2.imread(
            str(image_source)
        )

    elif hasattr(image_source, "read"):

        try:
            image_source.seek(0)
        except Exception:
            pass

        data = image_source.read()

        if not data:
            raise ValueError(
                "The uploaded image is empty."
            )

        array = np.frombuffer(
            data,
            dtype=np.uint8
        )

        image = cv2.imdecode(
            array,
            cv2.IMREAD_COLOR
        )

    elif isinstance(image_source, bytes):

        array = np.frombuffer(
            image_source,
            dtype=np.uint8
        )

        image = cv2.imdecode(
            array,
            cv2.IMREAD_COLOR
        )

    else:

        raise ValueError(
            "Unsupported image source."
        )

    if image is None:

        raise ValueError(
            "Unable to read the uploaded image. "
            "Please upload a valid JPG or PNG currency image."
        )

    return image


# ============================================================
# PREPROCESSING
# ============================================================

def preprocess_image_500(image):

    test_img = cv2.resize(
        image,
        (
            IMAGE_WIDTH_500,
            IMAGE_HEIGHT_500
        )
    )

    blur_test_img = cv2.GaussianBlur(
        test_img,
        (5, 5),
        0
    )

    gray_test_image = cv2.cvtColor(
        blur_test_img,
        cv2.COLOR_BGR2GRAY
    )

    return (
        test_img,
        blur_test_img,
        gray_test_image
    )


def preprocess_image_2000(image):

    test_img = cv2.resize(
        image,
        (
            IMAGE_WIDTH_2000,
            IMAGE_HEIGHT_2000
        )
    )

    blur_test_img = cv2.GaussianBlur(
        test_img,
        (5, 5),
        0
    )

    gray_test_image = cv2.cvtColor(
        blur_test_img,
        cv2.COLOR_BGR2GRAY
    )

    return (
        test_img,
        blur_test_img,
        gray_test_image
    )


# ============================================================
# SSIM
# ============================================================

def calculate_ssim(template_img, query_img):

    if template_img is None or query_img is None:
        return 0.0

    min_w = min(
        template_img.shape[1],
        query_img.shape[1]
    )

    min_h = min(
        template_img.shape[0],
        query_img.shape[0]
    )

    if min_w < 7 or min_h < 7:
        return 0.0

    img1 = cv2.resize(
        template_img,
        (min_w, min_h)
    )

    img2 = cv2.resize(
        query_img,
        (min_w, min_h)
    )

    if len(img1.shape) == 3:

        img1 = cv2.cvtColor(
            img1,
            cv2.COLOR_BGR2GRAY
        )

    if len(img2.shape) == 3:

        img2 = cv2.cvtColor(
            img2,
            cv2.COLOR_BGR2GRAY
        )

    return float(
        ssim(
            img1,
            img2
        )
    )


# ============================================================
# ORB FEATURE MATCHING
# ============================================================

def compute_orb(template_img, query_img):

    orb = cv2.ORB_create(
        nfeatures=700,
        scaleFactor=1.2,
        nlevels=8,
        edgeThreshold=15
    )

    kpts1, descs1 = orb.detectAndCompute(
        template_img,
        None
    )

    kpts2, descs2 = orb.detectAndCompute(
        query_img,
        None
    )

    if descs1 is None or descs2 is None:

        return (
            None,
            None,
            kpts1,
            kpts2,
            []
        )

    if len(descs1) < 4 or len(descs2) < 4:

        return (
            None,
            None,
            kpts1,
            kpts2,
            []
        )

    bf = cv2.BFMatcher(
        cv2.NORM_HAMMING,
        crossCheck=True
    )

    matches = bf.match(
        descs1,
        descs2
    )

    if len(matches) < 4:

        return (
            None,
            None,
            kpts1,
            kpts2,
            matches
        )

    dmatches = sorted(
        matches,
        key=lambda x: x.distance
    )

    src_pts = np.float32(
        [
            kpts1[m.queryIdx].pt
            for m in dmatches
        ]
    ).reshape(-1, 1, 2)

    dst_pts = np.float32(
        [
            kpts2[m.trainIdx].pt
            for m in dmatches
        ]
    ).reshape(-1, 1, 2)

    if len(src_pts) < 4 or len(dst_pts) < 4:

        return (
            None,
            dst_pts,
            kpts1,
            kpts2,
            dmatches
        )

    try:

        M, mask = cv2.findHomography(
            src_pts,
            dst_pts,
            cv2.RANSAC,
            5.0
        )

    except cv2.error:

        return (
            None,
            dst_pts,
            kpts1,
            kpts2,
            dmatches
        )

    if M is None:

        return (
            None,
            dst_pts,
            kpts1,
            kpts2,
            dmatches
        )

    h, w = template_img.shape[:2]

    pts = np.float32(
        [
            [0, 0],
            [0, h - 1],
            [w - 1, h - 1],
            [w - 1, 0]
        ]
    ).reshape(-1, 1, 2)

    try:

        dst = cv2.perspectiveTransform(
            pts,
            M
        )

    except cv2.error:

        dst = None

    return (
        dst,
        dst_pts,
        kpts1,
        kpts2,
        dmatches
    )


# ============================================================
# FEATURE 1-7 HELPER
# ============================================================

def _feature_result(
    feature_number,
    average_score,
    best_score,
    passed,
    best_image
):

    return {
        "feature": feature_number,
        "type": "SSIM",
        "average_score": round(
            float(average_score),
            4
        ),
        "max_score": round(
            float(best_score),
            4
        ),
        "passed": bool(passed),
        "image": best_image
    }


# ============================================================
# ₹500 FEATURES 1-7
# ============================================================

def test_features_1_to_7_500(
    test_img,
    blur_test_img,
    gray_test_image
):

    feature_results = []

    for feature_index in range(
        NUMBER_OF_FEATURES
    ):

        feature_number = (
            feature_index + 1
        )

        score_set = []

        best_score = -1.0
        best_image = None

        search_area = (
            SEARCH_AREA_LIST_500[
                feature_index
            ]
        )

        min_area = (
            FEATURE_AREA_LIMITS_LIST_500[
                feature_index
            ][0]
        )

        max_area = (
            FEATURE_AREA_LIMITS_LIST_500[
                feature_index
            ][1]
        )

        feature_directory = (
            FEATURE_DATASET_500
            / f"Feature {feature_number}"
        )

        for template_number in range(
            1,
            NUMBER_OF_TEMPLATES + 1
        ):

            template_path = (
                feature_directory
                / f"{template_number}.jpg"
            )

            if not template_path.exists():
                continue

            template_img = cv2.imread(
                str(template_path)
            )

            if template_img is None:
                continue

            template_img_blur = (
                cv2.GaussianBlur(
                    template_img,
                    (5, 5),
                    0
                )
            )

            template_img_gray = (
                cv2.cvtColor(
                    template_img_blur,
                    cv2.COLOR_BGR2GRAY
                )
            )

            test_img_mask = (
                gray_test_image.copy()
            )

            test_img_mask[
                :,
                :search_area[0]
            ] = 0

            test_img_mask[
                :,
                search_area[1]:
            ] = 0

            test_img_mask[
                :search_area[2],
                :
            ] = 0

            test_img_mask[
                search_area[3]:,
                :
            ] = 0

            (
                dst,
                dst_pts,
                kpts1,
                kpts2,
                dmatches
            ) = compute_orb(
                template_img_gray,
                test_img_mask
            )

            if dst is None:
                continue

            try:

                x, y, w, h = (
                    cv2.boundingRect(
                        np.int32(dst)
                    )
                )

            except cv2.error:

                continue

            feature_area = w * h

            if (
                feature_area < min_area
                or feature_area > max_area
            ):

                if (
                    dst_pts is None
                    or len(dst_pts) < 1
                ):
                    continue

                try:

                    x, y, w, h = (
                        cv2.boundingRect(
                            dst_pts
                        )
                    )

                except cv2.error:

                    continue

                feature_area = w * h

                if (
                    feature_area < min_area
                    or feature_area > max_area
                ):
                    continue

            if w <= 0 or h <= 0:
                continue

            x2 = min(
                x + w,
                blur_test_img.shape[1]
            )

            y2 = min(
                y + h,
                blur_test_img.shape[0]
            )

            x = max(
                0,
                x
            )

            y = max(
                0,
                y
            )

            if x2 <= x or y2 <= y:
                continue

            crop_img = (
                blur_test_img[
                    y:y2,
                    x:x2
                ]
            )

            score = calculate_ssim(
                template_img_blur,
                crop_img
            )

            score_set.append(
                score
            )

            if score > best_score:

                best_score = score
                best_image = crop_img.copy()

        if score_set:

            average_score = (
                sum(score_set)
                / len(score_set)
            )

        else:

            average_score = 0.0
            best_score = 0.0

        minimum_score = (
            MIN_SSIM_SCORE_LIST_500[
                feature_index
            ]
        )

        passed = (
            average_score >= minimum_score
            or best_score >= 0.79
        )

        feature_results.append(
            _feature_result(
                feature_number,
                average_score,
                best_score,
                passed,
                best_image
            )
        )

    return feature_results


# ============================================================
# ₹2000 FEATURES 1-7
# ============================================================

def test_features_2000_1_to_7(
    test_img,
    blur_test_img,
    gray_test_image
):
    """
    ₹2000 Feature 1-7 detector.

    Uses the real folders:

        Dataset/
            2000_Features Dataset/
                Feature 1/
                Feature 2/
                ...
                Feature 7/

    The available source code did not contain the original
    notebook's ₹2000 search-area/feature-area configuration,
    so this implementation searches the complete preprocessed
    note with ORB + homography + SSIM.

    It intentionally exists as a real function rather than
    raising NotImplementedError.
    """

    feature_results = []

    for feature_index in range(
        NUMBER_OF_FEATURES
    ):

        feature_number = (
            feature_index + 1
        )

        score_set = []

        best_score = -1.0
        best_image = None

        feature_directory = (
            FEATURE_DATASET_2000
            / f"Feature {feature_number}"
        )

        if not feature_directory.exists():

            feature_results.append(
                _feature_result(
                    feature_number,
                    0.0,
                    0.0,
                    False,
                    None
                )
            )

            continue

        for template_number in range(
            1,
            NUMBER_OF_TEMPLATES + 1
        ):

            template_path = (
                feature_directory
                / f"{template_number}.jpg"
            )

            if not template_path.exists():
                continue

            template_img = cv2.imread(
                str(template_path)
            )

            if template_img is None:
                continue

            template_img_blur = (
                cv2.GaussianBlur(
                    template_img,
                    (5, 5),
                    0
                )
            )

            template_img_gray = (
                cv2.cvtColor(
                    template_img_blur,
                    cv2.COLOR_BGR2GRAY
                )
            )

            (
                dst,
                dst_pts,
                kpts1,
                kpts2,
                dmatches
            ) = compute_orb(
                template_img_gray,
                gray_test_image
            )

            if dst is None:

                continue

            try:

                x, y, w, h = (
                    cv2.boundingRect(
                        np.int32(dst)
                    )
                )

            except cv2.error:

                continue

            if w <= 0 or h <= 0:
                continue

            x = max(
                0,
                x
            )

            y = max(
                0,
                y
            )

            x2 = min(
                x + w,
                blur_test_img.shape[1]
            )

            y2 = min(
                y + h,
                blur_test_img.shape[0]
            )

            if x2 <= x or y2 <= y:
                continue

            crop_img = (
                blur_test_img[
                    y:y2,
                    x:x2
                ]
            )

            score = calculate_ssim(
                template_img_blur,
                crop_img
            )

            score_set.append(
                score
            )

            if score > best_score:

                best_score = score
                best_image = crop_img.copy()

        if score_set:

            average_score = (
                sum(score_set)
                / len(score_set)
            )

        else:

            average_score = 0.0
            best_score = 0.0

        minimum_score = (
            MIN_SSIM_SCORE_LIST_2000[
                feature_index
            ]
        )

        passed = (
            average_score >= minimum_score
            or best_score >= 0.79
        )

        feature_results.append(
            _feature_result(
                feature_number,
                average_score,
                best_score,
                passed,
                best_image
            )
        )

    return feature_results


# ============================================================
# BLEED LINES COMMON FUNCTION
# ============================================================

def count_bleed_lines(
    image,
    crop_coordinates
):

    x1, y1, x2, y2 = (
        crop_coordinates
    )

    crop = image[
        y1:y2,
        x1:x2
    ]

    if crop.size == 0:

        return None, -1

    gray = cv2.cvtColor(
        crop,
        cv2.COLOR_BGR2GRAY
    )

    _, thresh = cv2.threshold(
        gray,
        130,
        255,
        cv2.THRESH_BINARY
    )

    result = []

    width = thresh.shape[1]

    for column_index in range(width):

        col = thresh[
            :,
            column_index:
            column_index + 1
        ]

        count = 0

        for row_index in range(
            len(col) - 1
        ):

            pixel1 = int(
                col[row_index][0]
            )

            pixel2 = int(
                col[row_index + 1][0]
            )

            if pixel1 not in (0, 255):
                pixel1 = 255

            if pixel2 not in (0, 255):
                pixel2 = 255

            if (
                pixel1 == 255
                and pixel2 == 0
            ):

                count += 1

        if 0 < count < 10:

            result.append(
                count
            )

    if not result:

        average_count = -1

    else:

        average_count = (
            sum(result)
            / len(result)
        )

    return (
        thresh,
        average_count
    )


# ============================================================
# ₹500 FEATURE 8
# ============================================================

def test_feature_8_500(image):

    thresh, line_count = (
        count_bleed_lines(
            image,
            (12, 120, 35, 240)
        )
    )

    passed = (
        4.7 <= line_count <= 5.6
    )

    return {
        "feature": 8,
        "type": "Bleed Lines",
        "line_count": round(
            line_count,
            2
        ) if line_count >= 0 else -1,
        "passed": passed,
        "image": thresh
    }


# ============================================================
# ₹500 FEATURE 9
# ============================================================

def test_feature_9_500(image):

    thresh, line_count = (
        count_bleed_lines(
            image,
            (1135, 120, 1155, 260)
        )
    )

    passed = (
        4.7 <= line_count <= 5.6
    )

    return {
        "feature": 9,
        "type": "Bleed Lines",
        "line_count": round(
            line_count,
            2
        ) if line_count >= 0 else -1,
        "passed": passed,
        "image": thresh
    }


# ============================================================
# ₹2000 FEATURE 8
# ============================================================

def test_feature_2000_8(image):

    thresh, line_count = (
        count_bleed_lines(
            image,
            (10, 80, 30, 230)
        )
    )

    passed = (
        6.7 <= line_count <= 7.6
    )

    return {
        "feature": 8,
        "type": "Bleed Lines",
        "line_count": round(
            line_count,
            2
        ) if line_count >= 0 else -1,
        "passed": passed,
        "image": thresh
    }


# ============================================================
# ₹2000 FEATURE 9
# ============================================================

def test_feature_2000_9(image):

    thresh, line_count = (
        count_bleed_lines(
            image,
            (1140, 90, 1160, 230)
        )
    )

    passed = (
        6.7 <= line_count <= 7.6
    )

    return {
        "feature": 9,
        "type": "Bleed Lines",
        "line_count": round(
            line_count,
            2
        ) if line_count >= 0 else -1,
        "passed": passed,
        "image": thresh
    }


# ============================================================
# NUMBER PANEL HELPER
# ============================================================

def _test_number_panel(
    test_img,
    gray_test_image,
    crop_coordinates,
    threshold_start,
    threshold_end
):

    x1, y1, x2, y2 = (
        crop_coordinates
    )

    crop = gray_test_image[
        y1:y2,
        x1:x2
    ]

    crop_bgr = test_img[
        y1:y2,
        x1:x2
    ]

    if crop.size == 0:

        return (
            0,
            False,
            crop_bgr
        )

    test_passed = False

    best_img = crop_bgr.copy()

    successful_images = []

    for threshold_value in range(
        threshold_start,
        threshold_end,
        5
    ):

        _, thresh = cv2.threshold(
            crop,
            threshold_value,
            255,
            cv2.THRESH_BINARY
        )

        copy_img = crop_bgr.copy()

        img = cv2.bitwise_and(
            crop,
            crop,
            mask=thresh
        )

        contours, hierarchy = (
            cv2.findContours(
                img,
                cv2.RETR_TREE,
                cv2.CHAIN_APPROX_NONE
            )
        )

        h_img, w_img = (
            img.shape[:2]
        )

        bounding_rect_list = []

        for contour in contours:

            x, y, w, h = (
                cv2.boundingRect(
                    contour
                )
            )

            if x != 0:

                bounding_rect_list.append(
                    [x, y, w, h]
                )

        bounding_rect_list.sort()

        res_list = []

        for rect in bounding_rect_list:

            x, y, w, h = rect

            if w * h > 150:

                res_list.append(
                    rect
                )

        i = 0

        while i < len(res_list):

            x, y, w, h = (
                res_list[i]
            )

            j = i + 1

            while j < len(res_list):

                x0, y0, w0, h0 = (
                    res_list[j]
                )

                if (
                    (x + w)
                    >= (x0 + w0)
                ):

                    res_list.pop(j)

                else:

                    break

            i += 1

        i = 0

        while i < len(res_list):

            x, y, w, h = (
                res_list[i]
            )

            if (
                h_img - (y + h)
            ) > 40:

                res_list.pop(i)

            elif h < 17:

                res_list.pop(i)

            else:

                i += 1

        for rect in res_list:

            x, y, w, h = rect

            cv2.rectangle(
                copy_img,
                (x, y),
                (x + w, y + h),
                (0, 0, 255),
                1
            )

        if len(res_list) == 9:

            test_passed = True

            successful_images.append(
                copy_img
            )

            if len(successful_images) == 3:

                break

    if successful_images:

        best_img = successful_images[
            min(
                len(successful_images) - 1,
                2
            )
        ]

    return (
        9 if test_passed else 0,
        test_passed,
        best_img
    )


# ============================================================
# ₹500 FEATURE 10
# ============================================================

def test_feature_10_500(
    test_img,
    gray_test_image
):

    characters, passed, best_img = (
        _test_number_panel(
            test_img,
            gray_test_image,
            (700, 410, 1080, 500),
            95,
            155
        )
    )

    return {
        "feature": 10,
        "type": "Number Panel",
        "characters": characters,
        "passed": passed,
        "image": best_img
    }


# ============================================================
# ₹2000 FEATURE 10
# ============================================================

def test_feature_2000_10(
    test_img,
    gray_test_image
):

    characters, passed, best_img = (
        _test_number_panel(
            test_img,
            gray_test_image,
            (760, 360, 1080, 440),
            90,
            155
        )
    )

    return {
        "feature": 10,
        "type": "Number Panel",
        "characters": characters,
        "passed": passed,
        "image": best_img
    }


# ============================================================
# BUILD RESULT
# ============================================================

def _build_detection_result(
    denomination,
    all_features
):

    passed_features = sum(
        1
        for feature in all_features
        if feature["passed"]
    )

    total_features = len(
        all_features
    )

    verification_percentage = (
        passed_features
        / total_features
        * 100
    ) if total_features else 0.0

    # Current integration rule used for both
    # denominations. Adjust after evaluating
    # genuine/fake validation samples.
    result = (
        "Genuine"
        if passed_features >= 5
        else "Counterfeit"
    )

    feature_summary = []

    for feature in all_features:

        summary = {
            key: value
            for key, value in feature.items()
            if key != "image"
        }

        feature_summary.append(
            summary
        )

    return {
        "result": result,
        "denomination": denomination,
        "passed_features": passed_features,
        "total_features": total_features,
        "verification_percentage": round(
            verification_percentage,
            2
        ),
        "features": feature_summary,
        "raw_features": all_features
    }


# ============================================================
# ₹500 MAIN DETECTOR
# ============================================================

def detect_500(image_source):

    image = load_image(
        image_source
    )

    (
        test_img,
        blur_test_img,
        gray_test_image
    ) = preprocess_image_500(
        image
    )

    features_1_to_7 = (
        test_features_1_to_7_500(
            test_img,
            blur_test_img,
            gray_test_image
        )
    )

    feature_8 = test_feature_8_500(
        test_img
    )

    feature_9 = test_feature_9_500(
        test_img
    )

    feature_10 = test_feature_10_500(
        test_img,
        gray_test_image
    )

    all_features = (
        features_1_to_7
        + [feature_8]
        + [feature_9]
        + [feature_10]
    )

    return _build_detection_result(
        500,
        all_features
    )


# ============================================================
# ₹2000 MAIN DETECTOR
# ============================================================

def detect_2000(image_source):

    image = load_image(
        image_source
    )

    (
        test_img,
        blur_test_img,
        gray_test_image
    ) = preprocess_image_2000(
        image
    )

    features_1_to_7 = (
        test_features_2000_1_to_7(
            test_img,
            blur_test_img,
            gray_test_image
        )
    )

    feature_8 = test_feature_2000_8(
        test_img
    )

    feature_9 = test_feature_2000_9(
        test_img
    )

    feature_10 = test_feature_2000_10(
        test_img,
        gray_test_image
    )

    all_features = (
        features_1_to_7
        + [feature_8]
        + [feature_9]
        + [feature_10]
    )

    return _build_detection_result(
        2000,
        all_features
    )


# ============================================================
# GENERIC DETECTOR
# ============================================================

def detect_currency(
    image_source,
    denomination
):
    """
    Main entry point used by Django.

    Example:
        detect_currency(uploaded_file, 500)
        detect_currency(uploaded_file, 2000)
    """

    denomination = int(
        denomination
    )

    if denomination == 500:

        return detect_500(
            image_source
        )

    if denomination == 2000:

        return detect_2000(
            image_source
        )

    raise ValueError(
        "Unsupported currency denomination. "
        "Supported denominations are 500 and 2000."
    )