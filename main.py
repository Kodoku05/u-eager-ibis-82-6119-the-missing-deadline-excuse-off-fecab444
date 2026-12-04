import os
from pathlib import Path


sentence = "Sorry, I confidently shipped to the second Friday I hallucinated, leaving our CTO waiting at the real Friday, which filed a bug report."
output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(sentence, encoding="utf-8")
