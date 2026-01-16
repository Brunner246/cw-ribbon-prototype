# PyQt6 Ribbon Prototype

This is a prototype application demonstrating a metadata-driven Ribbon UI for a CAD-like application using PyQt6.

## Structure
- `src/ui/ribbon`: Contains the custom Ribbon widget implementation.
- `src/core`: Contains the Plugin and Manager base classes.
- `main.py`: Entry point and plugin definitions.

## Requirements
- Python 3.9+
- PyQt6

## How to Run

### Using UV (Recommended)

If you have `uv` installed:

```bash
uv sync
uv run main.py
```

### Using standard pip

1. Install dependencies:
   ```bash
   pip install PyQt6
   ```

2. Run the application:
   ```bash
   python main.py
   ```

## Features
- **Ribbon UI**: Custom tabbed interface with panels.
- **Plugin System**: Metadata-based plugin discovery and placement.
- **Favorites**: "Home" tab shows favorite plugins.
- **Backward Compatibility**: Standard Menu Bar is automatically generated from plugins.
- **Developer Tab**: Hidden by default (Toggle `SHOW_DEVELOPER_TAB` in `src/ui/ribbon/builder.py`).
