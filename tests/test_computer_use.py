"""Small integration-package checks; no duplicate mdo deployment or desktop calls."""
import json
from pathlib import Path
import unittest
import zipfile
import hashlib

from computer_use import driver
from computer_use.__main__ import STATE
from computer_use.package import recipe,manifest


class ComputerUsePackage(unittest.TestCase):
    def test_bundled_package_rejects_unverified_program_directory(self):
        with self.assertRaises((ValueError, FileNotFoundError)):
            driver.extension_package(Path(__file__).parent)

    def test_public_template_contains_only_device_binding(self):
        package = manifest()
        self.assertEqual(package['kind'],'mcp')
        template = recipe()
        config = template["variants"][0]["config"]
        self.assertEqual(config["transport"]["program"], 'cua-driver.exe')
        self.assertEqual(template['inputs'],[])
        self.assertEqual(config["protocol_version"], "2026-07-28")
        self.assertEqual(config["transport"]["arguments"], ["mcp", "--direct"])
        self.assertNotIn(str(Path.cwd()), json.dumps(package))

    def test_existing_browser_grant_is_a_separate_explicit_variant(self):
        template = recipe()
        variants = {v["id"]: v for v in template["variants"]}
        self.assertTrue(variants["windows"]["default"])
        self.assertFalse(variants["windows-existing-profile"]["default"])
        ordinary = variants["windows"]["config"]["transport"]["arguments"]
        granted = variants["windows-existing-profile"]["config"]["transport"]["arguments"]
        self.assertNotIn("--grant", ordinary)
        self.assertEqual(granted, ordinary + ["--grant", "existing-profile"])
        self.assertNotIn("--dangerously-bypass-approvals", granted)

    def test_unverified_archive_cannot_create_install(self):
        # Reuse an existing tiny source file as invalid input, without temporary
        # copies of the app or official 94 MiB driver.
        target = STATE / "rejected-driver"
        self.assertFalse(target.exists())
        with self.assertRaisesRegex(ValueError, "archive size/SHA-256"):
            driver.install(target, Path(__file__))
        self.assertFalse(target.exists())

    def test_device_connection_requires_pinned_files(self):
        with self.assertRaises((ValueError, FileNotFoundError)):
            driver.connection(Path(__file__))

    def test_installed_driver_is_reused_and_template_is_not_mutated(self):
        installed = STATE / "cua" / driver.LOCK["version"]
        if not installed.exists():
            self.skipTest("Install the official driver to verify reuse")
        binary = driver.install(STATE)
        first = driver.connection(binary, True)
        second = driver.connection(binary)
        granted = driver.connection(binary, grant_existing_profile=True)
        self.assertTrue(first["enabled"])
        self.assertFalse(second["enabled"])
        self.assertEqual(first["transport"]["program"], str(binary))
        self.assertEqual(granted["transport"]["arguments"], ["mcp", "--direct", "--grant", "existing-profile"])
        self.assertEqual(second["transport"]["arguments"], ["mcp", "--direct"])

    def test_whole_directory_zip_contains_original_files_without_json_payloads(self):
        path=STATE/'computer-use-windows-x86_64.zip'
        if not path.exists():self.skipTest('Build the ordinary ZIP first')
        with zipfile.ZipFile(path) as archive:
            self.assertIsNone(archive.testzip())
            self.assertEqual(set(archive.namelist()),set(driver.LOCK['files'])|{'extension.json','mcp.json','README.md','LICENSE.md','provenance.json'})
            meta=json.loads(archive.read('extension.json'));self.assertEqual(meta,manifest())
            self.assertFalse(any(key in meta for key in ('format','files','resources','base64','min_build_id')))
            self.assertEqual(json.loads(archive.read('mcp.json')),recipe())
            self.assertIn(b'Copyright (c) 2025 Cua AI, Inc.',archive.read('LICENSE.md'))
            for name,expected in driver.LOCK['files'].items():
                self.assertEqual(hashlib.sha256(archive.read(name)).hexdigest(),expected['sha256'])
                if name.endswith('.exe'):self.assertTrue(archive.getinfo(name).external_attr>>16&0o111)


if __name__ == "__main__":
    unittest.main()
