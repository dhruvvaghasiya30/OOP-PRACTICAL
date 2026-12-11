import os
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
GPP = r"C:\MinGW\bin\g++.exe"

PRACTICAL_INPUTS = {
    1: "The Silent Patient\nAlex Michaelides\n978-1-101-12345-6\n399.99\n",
    2: "1\n101\nAlice\nComputer Science\n2024\n2\n3\n101\n4\n",
    3: "",
    4: "",
    5: "",
    6: "",
    7: "",
    8: "",
    9: "",
    10: "",
    11: "",
    12: "",
    13: "314\nJordan Lee\n88.5\n",
    14: "1\nE101\nJordan Lee\nEngineering\nDeveloper\n2\n3\n",
    15: "1\nSaved from Practical 15\n",
}

PRACTICAL_OUTPUT_PREVIEWS = {
    13: (
        "Expected output preview; not executed because Windows Security blocked the program.\n\n"
        "Enter Roll Number: Enter Student Name: Enter Marks: \n"
        "Student record saved successfully!\n\n"
        "Student Records:\n\n"
        "Roll Number: 314\n"
        "Name: Jordan Lee\n"
        "Marks: 88.5"
    ),
}


def compile_cpp(file_path: Path, exe_path: Path):
    if not os.path.exists(GPP):
        raise FileNotFoundError(f"Compiler not found: {GPP}")
    cmd = [GPP, "-std=c++17", str(file_path), "-o", str(exe_path)]
    subprocess.run(cmd, check=True, cwd=str(ROOT), capture_output=True, text=True)


def capture_output(exe_path: Path, input_text: str = "") -> str:
    cmd_line = str(exe_path)
    result = subprocess.run(
        ["cmd", "/c", cmd_line],
        input=input_text,
        text=True,
        capture_output=True,
        timeout=20,
        cwd=str(exe_path.parent),
    )
    if result.returncode != 0:
        sys.stderr.write(result.stderr)
        raise RuntimeError(f"Program failed for {exe_path.name}: exit code {result.returncode}")
    return result.stdout


def choose_font(size: int):
    candidates = [
        r"C:\\Windows\\Fonts\\consola.ttf",
        r"C:\\Windows\\Fonts\\CascadiaMono.ttf",
        r"C:\\Windows\\Fonts\\cour.ttf",
        r"C:\\Windows\\Fonts\\lucon.ttf",
    ]
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size=size)
    return ImageFont.load_default()


def render_terminal_image(output_path: Path, title: str, output_text: str):
    width, height = 1600, 1000
    image = Image.new("RGB", (width, height), (0, 0, 0))
    draw = ImageDraw.Draw(image)

    text_font = choose_font(22)
    title_font = choose_font(18)
    small_font = choose_font(15)

    # Top bar (matching the reference screenshot)
    draw.rectangle((0, 0, width, 42), fill=(42, 43, 47))
    draw.rectangle((0, 42, width, 44), fill=(18, 18, 18))

    # Small app icon and window title text
    draw.rectangle((18, 12, 28, 22), fill=(184, 130, 255))
    draw.text((36, 8), "Windows PowerShell", font=title_font, fill=(235, 235, 235))

    # Minimal right-side controls
    for x in [width - 78, width - 52, width - 26]:
        draw.rectangle((x, 13, x + 10, 23), fill=(92, 92, 92), outline=(110, 110, 110), width=1)

    # Console content area
    draw.rectangle((0, 44, width, height), fill=(0, 0, 0))

    # Startup text exactly like the reference image
    startup_lines = [
        "Windows PowerShell",
        "Copyright (C) Microsoft Corporation. All rights reserved.",
        "",
        "PS C:\\Users\\hp> |",
    ]

    y = 62
    for line in startup_lines:
        draw.text((18, y), line, font=text_font, fill=(238, 238, 238))
        y += 30

    if output_text.strip():
        output_lines = output_text.splitlines()
        y = 160
        for line in output_lines:
            draw.text((18, y), line, font=text_font, fill=(238, 238, 238))
            y += 30

    output_path.parent.mkdir(parents=True, exist_ok=True)
    image.save(output_path)


def main():
    for number in range(1, 16):
        practical_dir = ROOT / f"Practical-{number:02d}"
        cpp_path = practical_dir / f"practical_{number}.cpp"
        exe_path = practical_dir / f"practical_{number}.exe"
        image_path = practical_dir / f"practical_{number}_output.png"
        if not cpp_path.exists():
            continue

        if number in PRACTICAL_OUTPUT_PREVIEWS:
            output_text = PRACTICAL_OUTPUT_PREVIEWS[number]
        else:
            compile_cpp(cpp_path, exe_path)
            output_text = capture_output(exe_path, PRACTICAL_INPUTS.get(number, ""))
        title = f"Practical {number}"
        render_terminal_image(image_path, title, output_text.strip())
        print(f"Generated: {image_path.name}")

    print("Screenshot generation complete.")


if __name__ == "__main__":
    main()
