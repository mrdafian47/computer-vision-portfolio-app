# Computer Vision Portfolio App

A Django web application for exploring practical Computer Vision
examples built with Python, OpenCV, and NumPy.

Visitors can choose a category, upload an image, run an image-processing
operation, compare the original and processed result, and download the
output.

## Project status

**Stage:** MVP in progress. Basic (Resize and Color Space Conversion),
Transformation (Scaling), Filter (Gaussian Filter), Enhancement (CLAHE),
Noise (Gaussian Noise), Histogram (Grayscale Histogram), Morphology
(Morphology Operations), Contour (Contour Detection), and Detection
(Face) are implemented; the remaining features are planned.

The MVP starts with one representative algorithm per category. See
[`DESIGN.md`](DESIGN.md) for the product and architecture specification
and [`AGENTS.md`](AGENTS.md) for instructions intended for AI coding
agents and contributors.

## MVP technology stack

-   Python 3
-   Django
-   OpenCV (`opencv-python-headless`)
-   NumPy
-   Pillow
-   Django Templates
-   HTML, Tailwind CSS, and vanilla JavaScript
-   SQLite for local development

No authentication is required. Celery, Redis, Docker, and cloud
deployment are deferred until after the MVP.

## Planned categories and algorithms

  Category           Algorithms
  ------------------ ------------------------------------------------------------
  Basic              Resize, Color Space Conversion
  Contour            Contour Detection, Contour Drawing
  Detection          Face, Eye, Smile, Eyeglasses, Full Body
  Enhancement        CLAHE, Equalization, Sharpening
  Feature Matching   ORB, SIFT
  Filter             Mean Filter, Gaussian Filter, Median Filter, Bilateral Filter
  Histogram          Grayscale Histogram, Color Histogram
  Morphology         Morphology Operations
  Noise              Gaussian Noise, Salt & Pepper Noise, Poisson Noise
  Transformation     Scaling, Rotation, Translation

ORB matching requires two images. The proposed workflow is a reference
image and a query image, but the exact upload interaction remains to be
confirmed before implementation.

## Project structure

``` text
computer-vision-portfolio-app/
├── venv/                       # Local virtual environment (not committed)
├── core/                       # Django project configuration
├── web/                        # Django app, templates, static assets, views
├── docs/                       # Local documentation using MKDocs
├── opencv/                     # Reusable OpenCV algorithm modules
│   ├── basic/
│   ├── contour/
│   ├── detection/
│   ├── enhancement/
│   ├── feature_matching/
│   ├── filter/
│   ├── histogram/
│   ├── morphology/
│   ├── noise/
│   └── transformation/
├── media/                      # Temporary runtime files only, if needed
├── .gitignore
├── db.sqlite3                  # Local development database (not committed)
├── manage.py
├── requirements.txt
├── AGENTS.md
├── DESIGN.md
└── README.md
```

The `opencv/` package should remain independent of Django. Django views
coordinate HTTP requests and call reusable functions from the relevant
algorithm module.

## Local development setup

Commands below assume a Unix-like shell. Use the equivalent activation
command on Windows.

### 1. Create and enter the project directory

``` bash
mkdir computer-vision-portfolio-app
cd computer-vision-portfolio-app
```

### 2. Create and activate a virtual environment

``` bash
python3 -m venv venv
source venv/bin/activate
```

On Windows PowerShell:

``` powershell
py -3 -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

Create or update `requirements.txt` with verified compatible versions.
The initial package set is:

``` text
Django
numpy
opencv-python-headless
Pillow
```

Install:

``` bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

After installing and testing the environment, record exact tested
versions in `requirements.txt`:

``` bash
python -m pip freeze > requirements.txt
```

Review the generated file before committing. Keep only dependencies
appropriate to the project environment if the freeze includes unrelated
packages.

### 4. Create the Django project and app

If the project has not already been initialized:

``` bash
django-admin startproject core .
python manage.py startapp web
```

Create the root-level OpenCV package and category packages as needed:

``` bash
mkdir -p opencv/basic \
         opencv/histogram \
         opencv/noise \
         opencv/filter \
         opencv/enhancement \
         opencv/detection \
         opencv/feature_matching \
         opencv/morphology

touch opencv/__init__.py \
      opencv/basic/__init__.py \
      opencv/histogram/__init__.py \
      opencv/noise/__init__.py \
      opencv/filter/__init__.py \
      opencv/enhancement/__init__.py \
      opencv/detection/__init__.py \
      opencv/feature_matching/__init__.py \
      opencv/morphology/__init__.py
```

Add `web` to `INSTALLED_APPS` in `core/settings.py` and configure
templates, static assets, and the application URLs.

### 5. Initialize the database

``` bash
python manage.py migrate
```

### 6. Run the development server

``` bash
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in a browser.

### 7. Run the documentation server

```bash
mkdocs serve -a 127.0.0.1:9001
```

Open `http://127.0.0.1:9001/` in a browser.

This generates the static site in `site/`. Add `site/` to `.gitignore` if you do not want built documentation artifacts committed to the repository.

## Tailwind CSS

The frontend uses Tailwind CSS with Django Templates and vanilla
JavaScript. For the MVP, Tailwind is loaded through the Play CDN script
in the base template.

A compiled Tailwind CLI build is deferred until after the MVP. When it is
adopted, place the generated CSS in the app's static assets, include it
through Django's static-file template support, and document the required
Node.js version and build commands. Do not commit `node_modules/`.

## Image upload and privacy

MVP requirements:

-   Maximum upload size: **2 MiB (2,097,152 bytes) per image**.
-   Validate actual image content, not only the filename extension or
    browser MIME type.
-   Reject unsupported, empty, and corrupted images.
-   Enforce configured image-dimension and pixel-count limits.
-   Validate all processing parameters on the server.
-   Process images in memory where practical.
-   If temporary disk files are necessary, delete them on both success
    and failure.
-   Do not save uploaded images or processed outputs permanently.
-   Return the processed image to the browser and provide a download
    action.
-   Use appropriate no-cache headers for responses containing user
    images.

Images are uploaded to the server for Python/OpenCV processing. The
application should not retain them after processing, but this does not
mean image bytes never pass through server memory or hosting
infrastructure. Avoid making stronger privacy claims than the
implementation supports.

## Development commands

``` bash
# Activate the environment
source venv/bin/activate

# Install dependencies
python -m pip install -r requirements.txt

# Apply database migrations
python manage.py migrate

# Run the development server
python manage.py runserver

# Run tests
python manage.py test

# Check Django configuration
python manage.py check

# Update dependency versions after intentional changes
python -m pip freeze > requirements.txt
```

## Development guidelines

-   Read `AGENTS.md` before asking an AI coding agent to modify the
    repository.
-   Read `DESIGN.md` before changing architecture or user-facing
    behavior.
-   Keep OpenCV algorithms in `opencv/`, separate from Django views.
-   Keep views focused on request validation, orchestration, and
    responses.
-   Do not use OpenCV desktop GUI functions in server-side processing.
-   Update `requirements.txt` whenever Python dependencies change.
-   Add tests for validation, algorithms, cleanup, and download
    responses.
-   Never commit `venv/`, `db.sqlite3`, secrets, uploaded images, or
    generated result files.

## Roadmap

1.  Set up the Python environment, Django, dependencies, and Tailwind
    styling (CDN for the MVP).
2.  Build the homepage, category navigation, and processing page.
3.  Implement one algorithm per category.
4.  Add secure upload validation, temporary processing, preview, and
    download.
5.  Add tests, accessibility checks, and documentation.
6.  Consider Celery, Redis, Docker, and cloud deployment only after the
    MVP is stable.

## License

No license has been selected yet. Add a license before distributing or
accepting external contributions.
