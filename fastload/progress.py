from typing import Iterable, Optional
from tqdm import tqdm

def iter_with_progress(iterable: Iterable, desc: str = "Loading", total: Optional[int] = None) -> Iterable:
    """Wrap an iterable with tqdm progress bar."""
    return tqdm(iterable, desc=desc, total=total, unit="chunks")