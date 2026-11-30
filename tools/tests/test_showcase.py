"""Tests für tools/showcase.py und die Showcase-Teile von tools/posting.py (ohne Netz und ohne Browser).

Aufruf: python3 -m unittest tools/tests/test_showcase.py  (im Repo-Wurzelordner)
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import posting as P  # noqa: E402
import showcase as S  # noqa: E402


class Farben(unittest.TestCase):
    def test_kontrast_weiss_auf_dunkel(self):
        self.assertEqual(S.text_color("#6D1F25"), S.WHITE)
        self.assertEqual(S.text_color("#0B1220"), S.WHITE)

    def test_kontrast_navy_auf_hell(self):
        self.assertEqual(S.text_color("#F4C430"), S.NAVY)
        self.assertEqual(S.text_color("#F4F4F5"), S.NAVY)

    def test_mindestens_4_5_zu_1_wenn_moeglich(self):
        for c in ("#B31B1B", "#2D5016", "#3C5244", "#4A3F41", "#FFCA00", "#14B8A6", "#F59E0B"):
            fg = S.text_color(c)
            self.assertGreaterEqual(S.contrast(S.hex_rgb(c), S.hex_rgb(fg)), 4.5, c)

    def test_farbwahl_reihenfolge(self):
        self.assertEqual(S.pick_color("45,80,22", [], None), ("#2D5016", "theme-color"))
        # fast weißes theme-color taugt nicht: dann die Knopffarbe
        self.assertEqual(S.pick_color("244,244,245", [{"rgb": "216,32,32"}], "255,255,255")[1], "Knopf")
        self.assertEqual(S.pick_color(None, [{"rgb": "250,248,244"}], "250,248,244"), (S.NAVY, "Standard (keine brauchbare Farbe)"))
        self.assertEqual(S.pick_color("#121417", [], None), ("#121417", "theme-color"))


class Ablauf(unittest.TestCase):
    def test_dauer_12_bis_18_sekunden(self):
        for page in (500, 1500, 4000, 9000, 20000, 10 ** 9):
            tl = S.timeline(page, 1074)
            self.assertGreaterEqual(tl["total"], 12 - 1e-9, page)
            self.assertLessEqual(tl["total"], 18 + 1e-9, page)

    def test_schnitt_ab_8_fensterhoehen(self):
        self.assertFalse(S.timeline(8 * 1000, 1000)["cut"])
        self.assertTrue(S.timeline(8 * 1000 + 1, 1000)["cut"])

    def test_steht_am_anfang_und_endet_unten(self):
        tl = S.timeline(5000, 1000)
        self.assertEqual(S.position(tl, 0.5), (0, 0.0))
        self.assertEqual(S.position(tl, tl["total"]), (tl["reach"], 0.0))
        self.assertEqual(tl["reach"], 4000)

    def test_weich(self):
        self.assertEqual(S.ease(0), 0)
        self.assertEqual(S.ease(1), 1)
        self.assertLess(S.ease(0.1), 0.1)      # langsamer Anfang
        self.assertGreater(S.ease(0.9), 0.9)   # langsames Ende

    def test_langsam_genug(self):
        tl = S.timeline(4000, 1000)
        self.assertLessEqual(tl["reach"] / tl["scroll"], S.SPEED + 1)


class Layout(unittest.TestCase):
    def test_9x16_titel_und_fenster_im_3x4_bereich(self):
        lay = S.LAYOUTS["9x16"]
        top, bottom = lay["safe"]
        x, y, w, h = lay["window"]
        self.assertGreaterEqual(lay["title_y"], top)
        self.assertLessEqual(y + h, bottom)
        self.assertEqual(lay["size"], (1080, 1920))

    def test_4x5(self):
        lay = S.LAYOUTS["4x5"]
        x, y, w, h = lay["window"]
        self.assertEqual(lay["size"], (1080, 1350))
        self.assertLess(y + h, lay["logo_y"] - 30)


class Seiten(unittest.TestCase):
    def test_verbotene_seiten(self):
        for path in ("/impressum", "/datenschutz", "/agb", "/login", "/warenkorb", "/checkout", "/danke", "/404",
                     "/de/privacy", "/kontakt/danke", "/preisliste.pdf"):
            self.assertTrue(S.FORBIDDEN.search(path), path)
        for path in ("/", "/speisekarte", "/leistungen", "/termin", "/fliesen/konfigurator", "/de/menu"):
            self.assertFalse(S.FORBIDDEN.search(path), path)

    def test_domain_anzeige(self):
        self.assertEqual(S.display_domain("https://www.xn--wetzlar-schlsseldienst-3lc.de/"), "wetzlar-schlüsseldienst.de")
        self.assertEqual(S.display_url("https://www.lindener-ratsstuben.de/de/menu/"), "lindener-ratsstuben.de/de/menu")


class Texte(unittest.TestCase):
    good = {"texte": [{"zeile1": "Neue Website für X aus Wetzlar", "text": "Ich habe eine Speisekarte gebaut."},
                      {"zeile1": "Neue Website für X aus Wetzlar", "text": "Dazu eine Reservierung."}],
            "hashtags": "#gastronomie #wetzlar"}

    def test_gute_texte(self):
        self.assertEqual(S.check_texts(self.good), [])

    def test_telefonnummer_und_sie_form(self):
        bad = {"texte": [{"zeile1": "A", "text": "Ruf an: 06441 123456"}, {"zeile1": "B", "text": "Wir helfen Ihnen gern."}],
               "hashtags": "#a"}
        problems = " ".join(S.check_texts(bad))
        self.assertIn("Telefonnummer", problems)
        self.assertIn("Sie-Form", problems)

    def test_zwei_varianten(self):
        self.assertTrue(S.check_texts({"texte": self.good["texte"][:1], "hashtags": "#a"}))

    def test_text_pro_netzwerk(self):
        x = {"texte": self.good["texte"], "hashtags": "#gastronomie #wetzlar #wetzlar"}
        ig = P.showcase_text(x, 1, "instagram", "https://example.org")
        self.assertIn("Link in Bio", ig)
        self.assertIn("#gastronomie", ig)
        self.assertEqual(ig.count("#wetzlar"), 1)  # doppelte Hashtags fallen weg
        gmb = P.showcase_text(x, 2, "gmb", "https://example.org")
        self.assertNotIn("#", gmb)
        self.assertIn("Dazu eine Reservierung.", gmb)
        fb = P.showcase_text(x, 1, "facebook", "https://example.org/?utm_campaign=showcase")
        self.assertIn("https://example.org/?utm_campaign=showcase", fb)
        self.assertIn(P.CTA_SHOWCASE, fb)


class Limits(unittest.TestCase):
    def test_google_ohne_video_und_telefon(self):
        self.assertTrue(P.check_limits("gmb", "Text", 0, 1))
        self.assertTrue(P.check_limits("gmb", "Ruf an: 06441 123456", 1, 0))
        self.assertFalse(P.check_limits("gmb", "x" * 1500, 1, 0))
        self.assertTrue(P.check_limits("gmb", "x" * 1501, 1, 0))

    def test_instagram(self):
        self.assertTrue(P.check_limits("instagram", " ".join(f"#t{i}" for i in range(31)), 1, 0))
        self.assertTrue(P.check_limits("instagram", "x", 11, 0))
        self.assertFalse(P.check_limits("instagram", "x" * 2196, 10, 0))
        self.assertTrue(P.check_limits("instagram", "😅" * 1099, 1, 0))  # Emoji zählen doppelt


if __name__ == "__main__":
    unittest.main()
