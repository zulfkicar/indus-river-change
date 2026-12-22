"""Reconstruct the compact archive from original GeoTIFFs using Rasterio."""
import json
import sys
from pathlib import Path

import numpy as np
import rasterio
from rasterio.windows import Window
from hashlib import sha256

root = Path(__file__).resolve().parent
meta = json.loads((root / "sources.json").read_text())
frames = []
for date, url, digest in meta["records"]:
    # Supply a directory of YYYY_MM.tif files or read the public TIFF ranges.
    path = Path(sys.argv[1]) / (date + ".tif") if len(sys.argv) > 1 else "/vsicurl/" + url
    with rasterio.open(path) as src:
        assert src.crs.to_epsg() == 4326 and src.shape == (40000, 40000)
        assert np.allclose(tuple(src.transform)[:6], (.00025, 0, 70, 0, -.00025, 40),
                           rtol=0, atol=1e-12)
        crops = []
        for name, lat, lon in meta["sites"]:
            x = round((lon - 70) * 4000) - 480
            y = round((40 - lat) * 4000) - 320
            crops.append(src.read(1, window=Window(x, y, 960, 640)))
        frame = np.stack(crops)
        if sha256(frame.tobytes()).hexdigest() != digest:
            raise ValueError(f"Source mismatch: {date}")
        frames.append(frame)
np.savez_compressed(root / "water.npz", water=np.stack(frames))
