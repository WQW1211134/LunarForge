# test_lunarforge.py
"""
Tests for LunarForge module.
"""

import unittest
from lunarforge import LunarForge

class TestLunarForge(unittest.TestCase):
    """Test cases for LunarForge class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = LunarForge()
        self.assertIsInstance(instance, LunarForge)
        
    def test_run_method(self):
        """Test the run method."""
        instance = LunarForge()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
