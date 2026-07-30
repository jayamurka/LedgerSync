# test_ledgersync.py
"""
Tests for LedgerSync module.
"""

import unittest
from ledgersync import LedgerSync

class TestLedgerSync(unittest.TestCase):
    """Test cases for LedgerSync class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = LedgerSync()
        self.assertIsInstance(instance, LedgerSync)
        
    def test_run_method(self):
        """Test the run method."""
        instance = LedgerSync()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
