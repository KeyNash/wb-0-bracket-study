"""Build the currently executable WB-0 study artifacts.

The build intentionally reports unavailable FreeCAD/native CAD work as unverified.
"""

from pathlib import Path
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parent


def run_python(relative_path: str) -> int:
    return subprocess.run([sys.executable, str(ROOT / relative_path)], cwd=ROOT, check=False).returncode


def freecad_available() -> bool:
    try:
        import FreeCAD  # noqa: F401
        return True
    except ImportError:
        return False


def main() -> int:
    exit_codes = []
    exit_codes.append(run_python("calculations/wb0_calculation.py"))
    exit_codes.append(run_python("cad/wb0_geometry_report.py"))

    native_available = freecad_available()
    if native_available:
        exit_codes.append(run_python("cad/wb0_freecad.py"))
    else:
        report_path = ROOT / "exports" / "wb0_build_status.json"
        report = {
            "status": "partial",
            "freecad_native_build": "not available",
            "calculation_report": "generated",
            "geometry_report": "generated",
            "step_export": "not generated",
            "fcstd_document": "not generated",
            "limitations": [
                "FreeCAD Python module/runtime is unavailable.",
                "Native shape validity and STEP reopening are unverified.",
                "The design remains not approved for fabrication or installation.",
            ],
        }
        report_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")

    if not all(code == 0 for code in exit_codes):
        print("WB-0 build encountered an error")
    elif native_available:
        print("WB-0 artifact build complete; review the CAD report before closing verification")
    else:
        print("WB-0 partial artifact build complete; native FreeCAD/STEP verification remains unverified")
    return 0 if all(code == 0 for code in exit_codes) else 1


if __name__ == "__main__":
    raise SystemExit(main())
