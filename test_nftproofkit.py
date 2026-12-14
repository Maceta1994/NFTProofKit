# test_nftproofkit.py
"""
Tests for NFTProofKit module.
"""

import unittest
from nftproofkit import NFTProofKit

class TestNFTProofKit(unittest.TestCase):
    """Test cases for NFTProofKit class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = NFTProofKit()
        self.assertIsInstance(instance, NFTProofKit)
        
    def test_run_method(self):
        """Test the run method."""
        instance = NFTProofKit()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
