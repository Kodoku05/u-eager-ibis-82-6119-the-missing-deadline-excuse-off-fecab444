import os
from pathlib import Path


# Preserve the exact entry text.
excuse = "Sorry, I confidently shipped to the second Friday I hallucinated, leaving our CTO waiting at the real Friday, which filed a bug report."
output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(excuse, encoding="utf-8")
