import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from main import sentiment,analyze
class ReviewPulseTests(unittest.TestCase):
 def test_sentiment(self): self.assertEqual(sentiment("Excellent and helpful"),"positive"); self.assertEqual(sentiment("Late and broken"),"negative")
 def test_theme_counts(self): self.assertIn(("delivery",1),analyze([{"review":"Delivery arrived late"}])["top_themes"])
 def test_average_rating(self): self.assertEqual(analyze([{"review":"ok","rating":4},{"review":"fine","rating":2}])["average_rating"],3)
