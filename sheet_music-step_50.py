# === Stage 50: Тесты основных операций ===
# Project: SheetMusic
import unittest


class TestNote(unittest.TestCase):

    def test_create_note(self):
        note = Note(title="Moonlight Sonata", composer="Beethoven",
                    ensemble="Piano", key="c")
        self.assertEqual(note.title, "Moonlight Sonata")
        self.assertEqual(note.composer, "Beethoven")
        self.assertEqual(note.ensemble, "Piano")
        self.assertEqual(note.key, "c")

    def test_default_values(self):
        note = Note(title="Nocturne", composer="Chopin")
        self.assertEqual(note.ensemble, "")
        self.assertEqual(note.key, "")

    def test_edit_note_title(self):
        note = Note(title="Old", composer="X", ensemble="Y", key="z")
        note.title = "New"
        self.assertEqual(note.title, "New")

    def test_edit_note_composer(self):
        note = Note(title="T", composer="Old", ensemble="Y", key="z")
        note.composer = "New"
        self.assertEqual(note.composer, "New")

    def test_edit_note_ensemble(self):
        note = Note(title="T", composer="C", ensemble="Old", key="z")
        note.ensemble = "New"
        self.assertEqual(note.ensemble, "New")

    def test_edit_note_key(self):
        note = Note(title="T", composer="C", ensemble="E", key="Old")
        note.key = "New"
        self.assertEqual(note.key, "New")

    def test_edit_multiple_fields(self):
        note = Note(title="A", composer="B", ensemble="C", key="D")
        note.title = "E"
        note.composer = "F"
        note.ensemble = "G"
        note.key = "H"
        self.assertEqual(note.title, "E")
        self.assertEqual(note.composer, "F")
        self.assertEqual(note.ensemble, "G")
        self.assertEqual(note.key, "H")

    def test_note_equality(self):
        note1 = Note(title="S", composer="C", ensemble="E", key="K")
        note2 = Note(title="S", composer="C", ensemble="E", key="K")
        self.assertEqual(note1, note2)

    def test_note_inequality(self):
        note1 = Note(title="S", composer="C", ensemble="E", key="K")
        note2 = Note(title="S", composer="C", ensemble="E", key="Z")
        self.assertNotEqual(note1, note2)

    def test_note_inequality_composer(self):
        note1 = Note(title="S", composer="A", ensemble="E", key="K")
        note2 = Note(title="S", composer="B", ensemble="E", key="K")
        self.assertNotEqual(note1, note2)

    def test_note_inequality_ensemble(self):
        note1 = Note(title="S", composer="C", ensemble="A", key="K")
        note2 = Note(title="S", composer="C", ensemble="B", key="K")
        self.assertNotEqual(note1, note2)

    def test_note_inequality_key(self):
        note1 = Note(title="S", composer="C", ensemble="E", key="A")
        note2 = Note(title="S", composer="C", ensemble="E", key="B")
        self.assertNotEqual(note1, note2)

    def test_note_identity(self):
        note1 = Note(title="S", composer="C", ensemble="E", key="K")
        self.assertIsNot(note1, note2 := Note(title="S", composer="C",
                                              ensemble="E", key="K"))


if __name__ == "__main__":
    unittest.main()
