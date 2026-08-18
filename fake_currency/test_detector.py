from pathlib import Path

from ml_models.currency_detector.detector import detect_currency


# Project root = folder containing this test file
BASE_DIR = Path(__file__).resolve().parent

image_path = (
    BASE_DIR
    / "ml_models"
    / "currency_detector"
    / "Dataset"
    / "500_dataset"
    / "500_s1.jpg"
)

print("Testing image:")
print(image_path)
print("Exists:", image_path.exists())


if not image_path.exists():
    raise FileNotFoundError(
        f"Currency image not found:\n{image_path}"
    )


result = detect_currency(
    image_path,
    500
)


print("\n==============================")
print("CURRENCY DETECTION RESULT")
print("==============================")

print("Result:", result["result"])
print("Denomination:", result["denomination"])

print(
    "Passed:",
    result["passed_features"],
    "/",
    result["total_features"]
)

print(
    "Verification:",
    result["verification_percentage"],
    "%"
)

print("\nFeature Results:")

for feature in result["features"]:
    print(feature)