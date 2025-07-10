from pathlib import Path

URL: str = 'https://cataas.com/cat'
OUT_PATH: Path = Path(__file__).parent / 'cats'
OUT_PATH.mkdir(exist_ok=True, parents=True)
OUT_PATH = OUT_PATH.absolute()
