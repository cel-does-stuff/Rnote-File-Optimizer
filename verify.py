# Imports
import subprocess
from pdf2image import convert_from_path  # type: ignore
from PIL import ImageChops, ImageFilter
import os


# Run Rnote test
def rnoteVerify(inputFileName):
    # Run Rnote test command
    result = subprocess.run(
        [
            "flatpak",
            "run",
            "--command=rnote-cli",
            "com.github.flxzt.rnote",
            "test",
            inputFileName + "-smaller.rnote",
        ],
        capture_output=True,
        text=True,
        check=True,
    )

    # Check result from command
    if "succeeded" in result.stdout:
        return True
    else:
        return False


def visualTest(inputFileName, quietMode):
    # Get the two PDFs
    if not quietMode: print(f"\rGenerating {inputFileName}.pdf\033[K", end="", flush=True)
    subprocess.run(
        [
            "flatpak",
            "run",
            "--command=rnote-cli",
            "com.github.flxzt.rnote",
            "export",
            "doc",
            "-p",
            inputFileName + ".rnote",
            "-o",
            inputFileName + ".pdf",
        ],
        capture_output=True,
    )
    if not quietMode: print(f"\rGenerating {inputFileName}-smaller.pdf\033[K", end="", flush=True)
    subprocess.run(
        [
            "flatpak",
            "run",
            "--command=rnote-cli",
            "com.github.flxzt.rnote",
            "export",
            "doc",
            "-p",
            inputFileName + "-smaller.rnote",
            "-o",
            inputFileName + "-smaller.pdf",
        ],
        capture_output=True,
    )

    # Convert PDF to immages
    if not quietMode: print("\rConverting pdfs to immages\033[K", end="", flush=True)
    orginalFile = convert_from_path(inputFileName + ".pdf")
    smallerFile = convert_from_path(inputFileName + "-smaller.pdf")

    for i, (p1, p2) in enumerate(zip(orginalFile, smallerFile)):
        if not quietMode: print("\rBluring images to reduce invisble errors\033[K", end="", flush=True)
        p1_blur = p1.filter(ImageFilter.GaussianBlur(1))
        p2_blur = p2.filter(ImageFilter.GaussianBlur(1))

        if not quietMode: print("\rComparing images\033[K", end="", flush=True)
        diffImg = ImageChops.difference(p1_blur, p2_blur).point(
            lambda x: 255 if x > 75 else 0  # type: ignore
        )

        if not quietMode: print("\rRemoving PDFs\033[K", end="", flush=True)
        if diffImg.getbbox():
            diffImg.save(f"{inputFileName}_diff_page_{i + 1}.png")
            if os.path.exists(inputFileName + ".pdf"):
                os.remove(inputFileName + ".pdf")
            else:
                if not quietMode: print(f"Unable to remove {inputFileName}.pdf")

            if os.path.exists(inputFileName + "-smaller.pdf"):
                os.remove(inputFileName + "-smaller.pdf")
            else:
                if not quietMode: print(f"Unable to remove {inputFileName}-smaller.pdf")

            return False

    if not quietMode: print("\rRemoving PDFs\033[K", end="", flush=True)
    if os.path.exists(inputFileName + ".pdf"):
        os.remove(inputFileName + ".pdf")
    else:
        if not quietMode: print(f"Unable to remove {inputFileName}.pdf")

    if os.path.exists(inputFileName + "-smaller.pdf"):
        os.remove(inputFileName + "-smaller.pdf")
    else:
        if not quietMode: print(f"Unable to remove {inputFileName}-smaller.pdf")

    return True
