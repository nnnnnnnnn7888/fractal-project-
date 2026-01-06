"""
Interactive Data-Driven Fractal Art Generator (Streamlit)
- Upload any CSV
- Select numeric column (optional date column)
- Show preview + stats + chart
- Generate fractal art influenced by the data

Run:
  python -m streamlit run src/fractal_app.py
"""

import io
import numpy as np
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

# ---------------------------------------------------------------------
# PAGE CONFIG + STYLE
# ---------------------------------------------------------------------

st.set_page_config(page_title="Data-Driven Fractal Art", page_icon="🎨", layout="wide")

st.markdown(
    """
    <style>
    .main { background: linear-gradient(to bottom, #1a1a2e, #16213e); }
    h1, h2, h3 { color: #00fff5; font-family: 'Courier New', monospace; }
    p, li { color: #e8e8e8; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------
# FRACTAL FUNCTIONS
# ---------------------------------------------------------------------

def mandelbrot(h, w, max_iter, x_min, x_max, y_min, y_max):
    x = np.linspace(x_min, x_max, w)
    y = np.linspace(y_min, y_max, h)
    X, Y = np.meshgrid(x, y)
    C = X + 1j * Y

    Z = np.zeros_like(C)
    M = np.zeros(C.shape, dtype=np.float32)

    for i in range(max_iter):
        mask = np.abs(Z) <= 2
        Z[mask] = Z[mask] ** 2 + C[mask]
        M[mask] = i

    return M


def julia(h, w, max_iter, c_real, c_imag, x_min=-2, x_max=2, y_min=-2, y_max=2):
    x = np.linspace(x_min, x_max, w)
    y = np.linspace(y_min, y_max, h)
    X, Y = np.meshgrid(x, y)
    Z = X + 1j * Y

    C = complex(c_real, c_imag)
    M = np.zeros(Z.shape, dtype=np.float32)

    for i in range(max_iter):
        mask = np.abs(Z) <= 2
        Z[mask] = Z[mask] ** 2 + C
        M[mask] = i

    return M


def burning_ship(h, w, max_iter, x_min=-2, x_max=1, y_min=-2, y_max=1):
    x = np.linspace(x_min, x_max, w)
    y = np.linspace(y_min, y_max, h)
    X, Y = np.meshgrid(x, y)
    C = X + 1j * Y

    Z = np.zeros_like(C)
    M = np.zeros(C.shape, dtype=np.float32)

    for i in range(max_iter):
        mask = np.abs(Z) <= 2
        # abs on real/imag gives the "burning ship" look
        Zm = np.abs(Z[mask].real) + 1j * np.abs(Z[mask].imag)
        Z[mask] = Zm ** 2 + C[mask]
        M[mask] = i

    return M


# ---------------------------------------------------------------------
# COLOR MAPS
# ---------------------------------------------------------------------

def create_colormap(name: str) -> LinearSegmentedColormap:
    schemes = {
        "Deep Ocean": ["#000033", "#000066", "#0000ff", "#0066ff", "#00ffff"],
        "Fire": ["#000000", "#330000", "#ff0000", "#ff6600", "#ffff00"],
        "Purple Dream": ["#1a0033", "#330066", "#6600cc", "#9933ff", "#cc99ff"],
        "Forest": ["#001a00", "#003300", "#006600", "#00cc00", "#66ff66"],
        "Sunset": ["#1a0000", "#660033", "#cc0066", "#ff6699", "#ffccdd"],
        "Neon": ["#000000", "#ff00ff", "#00ffff", "#ffff00", "#ffffff"],
        "Grayscale": ["#000000", "#333333", "#666666", "#999999", "#ffffff"],
        "Rainbow": ["#ff0000", "#ff7f00", "#ffff00", "#00ff00", "#0000ff", "#4b0082", "#9400d3"],
    }
    colors = schemes.get(name, schemes["Deep Ocean"])
    return LinearSegmentedColormap.from_list(name, colors)


# ---------------------------------------------------------------------
# HELPERS: DATA -> FRACTAL PARAMS
# ---------------------------------------------------------------------

def safe_float(x, default=0.0) -> float:
    try:
        v = float(x)
        if np.isnan(v) or np.isinf(v):
            return default
        return v
    except Exception:
        return default


def compute_data_driven_iterations(series: pd.Series) -> int:
    """Higher variability -> higher max_iter (bounded)."""
    if series is None or len(series) < 5:
        return 120
    mu = safe_float(series.mean(), 0.0)
    sigma = safe_float(series.std(), 0.0)
    ratio = sigma / (abs(mu) + 1e-9)
    return int(np.clip(80 + ratio * 320, 50, 500))


def suggest_palette_from_column(col_name: str) -> str | None:
    key = (col_name or "").lower()
    # Heuristics for common pollutant/finance naming
    rules = [
        ("no2", "Neon"),
        ("pm2", "Fire"),
        ("pm10", "Sunset"),
        ("o3", "Deep Ocean"),
        ("co2", "Purple Dream"),
        ("temp", "Forest"),
        ("price", "Rainbow"),
        ("sales", "Rainbow"),
    ]
    for token, palette in rules:
        if token in key:
            return palette
    return None


# ---------------------------------------------------------------------
# UI: HEADER
# ---------------------------------------------------------------------

st.title("🎨 Data-Driven Fractal Art Generator")
st.markdown("Create fractal art influenced by any CSV dataset.")
st.markdown("---")

# ---------------------------------------------------------------------
# SIDEBAR: DATA LAYER
# ---------------------------------------------------------------------

st.sidebar.header("📊 Data layer")

show_data_layer = st.sidebar.checkbox(
    "Show a CSV dataset on the page",
    value=True,
    help="Upload any CSV, preview it, and drive fractal settings from one numeric column.",
)

df = None
dff = None
numeric_cols = []
selected_numeric_col = None
selected_date_col = "None"
series = None

data_driven_iterations = None
suggested_palette = None

MAX_PREVIEW_ROWS = 50_000

if show_data_layer:
    uploaded_csv = st.sidebar.file_uploader("Upload any CSV", type=["csv"])

    if uploaded_csv is None:
        st.info("Upload a CSV using the sidebar to enable the data-driven mode.")
    else:
        # Size info (useful for sample mode)
        size_mb = getattr(uploaded_csv, "size", 0) / (1024 * 1024)
        st.sidebar.caption(f"File size: {size_mb:.1f} MB")

        default_sample_mode = True if size_mb >= 30 else False
        sample_mode = st.sidebar.checkbox(
            "Sample mode (faster for big files)",
            value=default_sample_mode,
            help=f"If on, loads only the first {MAX_PREVIEW_ROWS:,} rows.",
        )

        read_kwargs = dict(low_memory=False)
        if sample_mode:
            read_kwargs["nrows"] = MAX_PREVIEW_ROWS

        try:
            df = pd.read_csv(uploaded_csv, **read_kwargs)
            df.columns = [str(c).strip() for c in df.columns]
        except Exception as e:
            st.error(f"Could not read CSV: {e}")
            st.stop()

        # Choose numeric column
        numeric_cols = df.select_dtypes(include=["number"]).columns.tolist()
        if not numeric_cols:
            st.error("No numeric columns found in this CSV. Upload a CSV with at least one numeric column.")
            st.stop()

        selected_numeric_col = st.sidebar.selectbox("Numeric column to drive fractal", numeric_cols)

        # Optional date column (user chooses, no guessing)
        date_options = ["None"] + df.columns.tolist()
        selected_date_col = st.sidebar.selectbox("Date/time column (optional)", date_options, index=0)

        dff = df.copy()

        # Date parsing only if user picked a column
        if selected_date_col != "None":
            dff[selected_date_col] = pd.to_datetime(dff[selected_date_col], errors="coerce")
            # Drop NaT rows; if everything becomes NaT, fall back to no-date behaviour
            if dff[selected_date_col].notna().sum() > 0:
                dff = dff.dropna(subset=[selected_date_col]).sort_values(selected_date_col)
            else:
                selected_date_col = "None"

        series = dff[selected_numeric_col].dropna()

        # Compute stats and data-driven iteration
        data_driven_iterations = compute_data_driven_iterations(series)
        suggested_palette = suggest_palette_from_column(selected_numeric_col)

        # Show dataset preview + chart
        st.subheader("📊 Dataset preview")

        c1, c2, c3 = st.columns(3)
        c1.metric("Mean", f"{safe_float(series.mean()):.3f}")
        c2.metric("Std dev", f"{safe_float(series.std()):.3f}")
        c3.metric("Max", f"{safe_float(series.max()):.3f}")

        st.caption("Preview (top rows)")
        st.dataframe(dff.head(30), use_container_width=True)

        st.caption(f"Trend: {selected_numeric_col}")
        if selected_date_col != "None" and not dff.empty:
            plot_df = dff[[selected_date_col, selected_numeric_col]].dropna().set_index(selected_date_col)
            st.line_chart(plot_df)
        else:
            st.line_chart(dff[[selected_numeric_col]].dropna())

        st.markdown("---")

# ---------------------------------------------------------------------
# SIDEBAR: FRACTAL CONTROLS
# ---------------------------------------------------------------------

st.sidebar.header("🌀 Fractal controls")

fractal_type = st.sidebar.selectbox("Fractal type", ["Mandelbrot Set", "Julia Set", "Burning Ship"])

resolution = st.sidebar.slider("Resolution", 400, 1200, 800, 100)

# Max iterations: user slider + optional override from data
max_iter_manual = st.sidebar.slider("Max iterations (manual)", 50, 500, 120, 10)

use_data_for_iterations = st.sidebar.checkbox(
    "Use data to set iterations",
    value=True if data_driven_iterations is not None else False,
    help="Maps variability in the selected numeric column to fractal iterations.",
)

max_iter = max_iter_manual
if use_data_for_iterations and data_driven_iterations is not None:
    st.sidebar.caption(f"Data-driven iterations: {data_driven_iterations}")
    max_iter = data_driven_iterations

color_scheme = st.sidebar.selectbox(
    "Color scheme",
    ["Deep Ocean", "Fire", "Purple Dream", "Forest", "Sunset", "Neon", "Grayscale", "Rainbow"],
)

if suggested_palette:
    if st.sidebar.checkbox(f"Use suggested palette ({suggested_palette})", value=False):
        color_scheme = suggested_palette

st.sidebar.markdown("---")

# Type-specific controls
if fractal_type == "Mandelbrot Set":
    st.sidebar.subheader("Zoom & pan")
    zoom = st.sidebar.slider("Zoom", 0.5, 12.0, 1.0, 0.5)
    x_center = st.sidebar.slider("X center", -2.0, 1.0, -0.5, 0.1)
    y_center = st.sidebar.slider("Y center", -1.5, 1.5, 0.0, 0.1)

    width = 3.0 / zoom
    height = 2.0 / zoom
    x_min, x_max = x_center - width / 2, x_center + width / 2
    y_min, y_max = y_center - height / 2, y_center + height / 2

    with st.spinner("Generating Mandelbrot set..."):
        fractal_data = mandelbrot(resolution, resolution, max_iter, x_min, x_max, y_min, y_max)

elif fractal_type == "Julia Set":
    st.sidebar.subheader("Julia parameters")
    c_real = st.sidebar.slider("C real", -1.0, 1.0, -0.7, 0.05)
    c_imag = st.sidebar.slider("C imag", -1.0, 1.0, 0.27, 0.05)
    st.sidebar.caption(f"c = {c_real:.2f} + {c_imag:.2f}i")

    with st.spinner("Generating Julia set..."):
        fractal_data = julia(resolution, resolution, max_iter, c_real, c_imag)

else:
    st.sidebar.subheader("Zoom")
    zoom = st.sidebar.slider("Zoom", 0.5, 6.0, 1.0, 0.5)
    width = 3.0 / zoom
    height = 3.0 / zoom

    with st.spinner("Generating Burning Ship..."):
        fractal_data = burning_ship(resolution, resolution, max_iter, -2, -2 + width, -2, -2 + height)

# ---------------------------------------------------------------------
# DISPLAY FRACTAL
# ---------------------------------------------------------------------

cmap = create_colormap(color_scheme)
fig, ax = plt.subplots(figsize=(12, 10), facecolor="black")

im = ax.imshow(fractal_data, cmap=cmap, interpolation="bilinear", origin="lower")
ax.axis("off")
fig.tight_layout(pad=0)

cbar = plt.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
cbar.set_label("Iterations", color="white")
cbar.ax.yaxis.set_tick_params(color="white")
plt.setp(plt.getp(cbar.ax.axes, "yticklabels"), color="white")

st.pyplot(fig)

# ---------------------------------------------------------------------
# DOWNLOAD + METRICS
# ---------------------------------------------------------------------

col1, col2, col3 = st.columns(3)

with col1:
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=150, bbox_inches="tight", facecolor="black", edgecolor="none")
    buf.seek(0)
    st.download_button(
        label="📥 Download PNG",
        data=buf,
        file_name=f"{fractal_type.lower().replace(' ', '_')}.png",
        mime="image/png",
    )

with col2:
    st.metric("Pixels", f"{resolution * resolution:,}")

with col3:
    st.metric("Max iterations used", f"{max_iter}")

st.markdown("---")

with st.expander("What this app does"):
    st.markdown(
        """
- Upload any CSV
- Select one numeric column
- Compute simple stats (mean/std/max) and show a trend chart
- Generate fractal art where data variability can control fractal iterations

This lets the fractal act as a computational, artistic representation of the dataset.
        """.strip()
    )
