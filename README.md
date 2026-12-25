# Photo Calendar Wallpaper

A lightweight Python tool that transforms your favorite photographs into beautiful monthly desktop calendar wallpapers.

Generate 12 high-resolution wallpapers for a year, featuring a minimalist calendar overlay with both Gregorian and Chinese lunar dates.

## Preview

![Calendar Wallpaper Preview 1](assets/2027-01-January.png)

![Calendar Wallpaper Preview 2](assets/2027-02-February.png)

## Features

- **12 Monthly Wallpapers** – Generate a separate wallpaper for each month of the target year.
- **Photo-Based Design** – Use your own photographs as full-screen backgrounds.
- **Dual Calendar** – Display Gregorian dates alongside Chinese lunar dates.
- **Minimalist Layout** – A translucent calendar panel positioned in the corner.
- **Automatic Image Cropping** – Resize and crop photographs to fit your target screen resolution.
- **Multiple Resolutions** – Support Full HD (1920×1080), QHD (2560×1440), and 4K (3840×2160).

## Requirements

- Python 3.10+
- Pillow
- lunar_python

## Installation

Clone the repository:

```bash
git clone https://github.com/Zhiyu-Lei/Photo-Calendar-Wallpaper.git
cd Photo-Calendar-Wallpaper
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Usage

### 1. Prepare Your Photos

Place 12 landscape photographs in the `photos/` directory.

Name them according to their corresponding months:

| Filename | Month |
|---|---|
| `01.jpg` | January |
| `02.jpg` | February |
| ... | ... |
| `12.jpg` | December |

Supported formats: JPG, JPEG, PNG, and WebP.

For best results, use high-resolution landscape photographs with a 16:9 aspect ratio. Leave sufficient visual space in the corner for the calendar overlay.

### 2. Generate Wallpapers

Run:

```bash
python photo-calendar.py
```

The generated wallpapers will be saved in `wallpapers/`.

### 3. Customize Output

Choose a different resolution:

```bash
python photo-calendar.py --size 3840x2160
```

Move the calendar to the top-left corner:

```bash
python photo-calendar.py --position top-left
```

Specify custom input and output directories:

```bash
python photo-calendar.py --photos ./photos --out ./wallpapers
```

## Customization

You can customize the visual appearance by modifying the parameters in `photo-calendar.py`:

- Calendar panel transparency and background color
- Calendar position and dimensions
- Date spacing and calendar layout
- Wallpaper resolution
- Calendar year

The script is designed to be reusable for future years by changing the target year and replacing the photographs.

## Data & Licensing

- **Source Code:** Licensed under the MIT License.
- **Fonts:** Arimo and Noto Sans SC are distributed under their respective open-source licenses. See the original font repositories for license details.
- **Photographs:** This project does not include copyrighted photographs. Users are responsible for ensuring that photographs they use are properly licensed for their intended purpose.
- **Lunar Calendar:** Lunar date conversion is provided by the [`lunar-python`](https://pypi.org/project/lunar-python/) package.

## Acknowledgements

- [Pillow](https://python-pillow.org/) – Python Imaging Library.
- [lunar-python](https://pypi.org/project/lunar-python/) – Chinese lunar calendar conversion.
- [Arimo](https://fonts.google.com/specimen/Arimo) – Open-source sans-serif font.
- [Noto Sans SC](https://fonts.google.com/noto/specimen/Noto+Sans+SC) – Simplified Chinese font.

---

Made with Python, photography, and a little love for Boston.
