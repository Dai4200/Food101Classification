
import zipfile
from pathlib import Path
from collections import Counter
import shutil

# ----------------------------------
# 1. Configuration
# ----------------------------------

ZIP_PATH = Path("data/food-101.zip")

OUTPUT_DIR = Path("data/food-101-selected")
IMAGES_DIR = OUTPUT_DIR / "images"
META_DIR = OUTPUT_DIR / "meta"

selected_classes = [
    "apple_pie",
    "baby_back_ribs",
    "cheesecake",
    "chicken_curry",
    "chicken_wings",
    "chocolate_cake",
    "french_fries",
    "hamburger",
    "hot_dog",
    "ice_cream",
    "lasagna",
    "macaroni_and_cheese",
    "nachos",
    "omelette",
    "pancakes",
    "pizza",
    "ramen",
    "spaghetti_bolognese",
    "sushi",
    "waffles"
]

# ----------------------------------
# 2. Check ZIP file
# ----------------------------------

if not ZIP_PATH.exists():
    raise FileNotFoundError(f"ZIP not found: {ZIP_PATH}")

print("Opening Food-101 archive...")

# ----------------------------------
# 3. Read original metadata
# ----------------------------------

with zipfile.ZipFile(ZIP_PATH, "r") as archive:

    filenames = set(archive.namelist())

    # Automatically locate the metadata folder
    train_metadata = [
        name for name in filenames
        if name.endswith("meta/train.txt")
    ]

    if not train_metadata:
        raise FileNotFoundError("Could not locate train.txt")

    train_path = train_metadata[0]
    prefix = train_path[:-len("meta/train.txt")]

    test_path = prefix + "meta/test.txt"

    if test_path not in filenames:
        raise FileNotFoundError("Could not locate test.txt")

    print("Dataset prefix:", prefix)

    train_lines = (
        archive.read(train_path)
        .decode("utf-8")
        .splitlines()
    )

    test_lines = (
        archive.read(test_path)
        .decode("utf-8")
        .splitlines()
    )

    # ----------------------------------
    # 4. Filter selected categories
    # ----------------------------------

    train_selected = [
        line.strip() for line in train_lines
        if line.strip().split("/")[0] in selected_classes
    ]

    test_selected = [
        line.strip() for line in test_lines
        if line.strip().split("/")[0] in selected_classes
    ]

    print("Training images:", len(train_selected))
    print("Testing images:", len(test_selected))

    # ----------------------------------
    # 5. Create output directories
    # ----------------------------------

    IMAGES_DIR.mkdir(parents=True, exist_ok=True)
    META_DIR.mkdir(parents=True, exist_ok=True)

    # ----------------------------------
    # 6. Extract selected images only
    # ----------------------------------

    all_selected = train_selected + test_selected

    missing_images = []
    extracted = 0

    for i, image_name in enumerate(all_selected, start=1):

        image_file = prefix + "images/" + image_name + ".jpg"

        if image_file not in filenames:
            missing_images.append(image_file)
            continue

        destination = IMAGES_DIR / (image_name + ".jpg")
        destination.parent.mkdir(parents=True, exist_ok=True)

        with archive.open(image_file) as source:
            with destination.open("wb") as target:
                shutil.copyfileobj(source, target)

        extracted += 1

        if i % 500 == 0:
            print(f"Extracted {i}/{len(all_selected)} images")

    # ----------------------------------
    # 7. Save filtered metadata
    # ----------------------------------

    (META_DIR / "train.txt").write_text(
        "\n".join(train_selected) + "\n"
    )

    (META_DIR / "test.txt").write_text(
        "\n".join(test_selected) + "\n"
    )

    (META_DIR / "classes.txt").write_text(
        "\n".join(selected_classes) + "\n"
    )

    # ----------------------------------
    # 8. Final results
    # ----------------------------------

    print("\nExtraction complete!")
    print("Images extracted:", extracted)
    print("Missing images:", len(missing_images))

    print("\nTraining distribution:")
    print(Counter(x.split("/")[0] for x in train_selected))

    print("\nTesting distribution:")
    print(Counter(x.split("/")[0] for x in test_selected))

    if missing_images:
        print("\nWARNING: Some images were missing!")
        print(missing_images[:10])

