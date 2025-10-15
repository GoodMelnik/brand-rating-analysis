import sys
import subprocess
from pathlib import Path

def test_cli_missing_file():
    project_root = Path(__file__).resolve().parents[1]
    script_path = project_root / "brand_rating.py"
    fake_csv = project_root / "no_such_file.csv"

    proc = subprocess.run(
        [sys.executable, str(script_path), "--files", str(fake_csv), "--report", "average-rating"],
        capture_output=True,
        text=True,
        cwd=str(project_root),
    )

    # Ожидаем неуспешный код возврата и наше сообщение из main()
    assert proc.returncode != 0
    assert "Файл не найден:" in (proc.stdout + proc.stderr)
