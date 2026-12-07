import tempfile
import unittest
import zipfile
from pathlib import Path

from cbr2cbz.cbr2cbz import convert_cbr_to_cbz


class ConvertCbrToCbzTests(unittest.TestCase):
    def test_converts_fixture_with_expected_files(self):
        cbr_path = Path(__file__).parent / "data" / "test1.cbr"

        with tempfile.TemporaryDirectory() as temp_dir:
            cbz_path = Path(temp_dir) / "test1.cbz"
            convert_cbr_to_cbz(cbr_path, cbz_path)

            with zipfile.ZipFile(cbz_path) as cbz:
                self.assertCountEqual(
                    cbz.namelist(),
                    ["Page_from_Miss_Fury_2.png", "Miss_Fury_2_Page_5.jpg"],
                )


if __name__ == "__main__":
    unittest.main()
