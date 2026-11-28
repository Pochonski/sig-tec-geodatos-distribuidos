"""Regresión del informe 2PC al ejecutar la entrega fuera de un checkout Git."""
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from test_recovery import source_metadata


class SourceMetadataTests(unittest.TestCase):
    def test_zip_sin_git_conserva_commit_del_paquete(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / 'ops').mkdir()
            revision = 'e3b4ac76acbbac7f8e70f03949d60ae5658deea0'
            (root / 'ENTREGA.txt').write_text('SIG-TEC\nCommit: ' + revision + '\n', encoding='utf-8')
            metadata = source_metadata(root / 'ops')
            self.assertEqual(metadata['base_commit'], revision)
            self.assertEqual(metadata['source_type'], 'zip')

    def test_fuente_sin_metadatos_no_inventa_commit(self):
        with tempfile.TemporaryDirectory() as folder:
            metadata = source_metadata(Path(folder))
            self.assertIsNone(metadata['base_commit'])
            self.assertEqual(metadata['source_type'], 'unknown')

    def test_checkout_conserva_sha_de_git(self):
        revision = 'e3b4ac76acbbac7f8e70f03949d60ae5658deea0'
        with patch('test_recovery.subprocess.check_output', return_value=revision + '\n'):
            metadata = source_metadata()
        self.assertEqual(metadata['source_type'], 'git')
        self.assertEqual(metadata['base_commit'], revision)


if __name__ == '__main__':
    unittest.main(verbosity=2)
