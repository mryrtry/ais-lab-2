import unittest
import os
import json
from swiplserver import PrologMQI, create_posix_path
from main import translate_term, EXAMPLE_QUERIES


class TestPirateDSS(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open("config.json", "r", encoding="utf-8") as f:
            cls.config = json.load(f)
        cls.term_mapping = cls.config["term_mapping"]
        cls.inv_term_mapping = {v: k for k, v in cls.term_mapping.items()}
        cls.mqi = PrologMQI()
        cls.prolog = cls.mqi.create_thread()
        kb_path = create_posix_path(os.path.abspath("pirate_kb.pl"))
        cls.prolog.query(f'consult("{kb_path}")')

    @classmethod
    def tearDownClass(cls):
        cls.prolog.stop()
        cls.mqi.stop()

    def _get_response(self, query: str) -> str:
        from main import PATTERNS
        user_input = query.strip()
        for entry in PATTERNS:
            import re
            m = re.fullmatch(entry["regex"], user_input, re.IGNORECASE)
            if m:
                groups = m.groups()
                do_translate = entry.get("translate", False)
                translated_args = []
                for g in groups:
                    clean_g = g.strip()
                    if do_translate:
                        prolog_term = translate_term(clean_g)
                    else:
                        prolog_term = clean_g
                    safe_term = prolog_term.replace("'", "''")
                    translated_args.append(safe_term)

                query_text = entry["query_template"].format(*translated_args)
                try:
                    result = self.prolog.query(query_text)
                except Exception:
                    return "❌ Ошибка Prolog"

                # === ОБРАБОТКА РЕЗУЛЬТАТА ===
                if isinstance(result, bool):
                    has_results = result
                    formatted = ""
                elif result and isinstance(result, list):
                    has_results = True
                    if "formatter" in entry:
                        if entry["formatter"] in ("treasure_islands", "safe_treasure_islands"):
                            parts = []
                            for r in result:
                                island = r.get('Island') or r.get('island', '')
                                treasure = r.get('Treasure') or r.get('treasure', '')
                                treasure_rus = self.inv_term_mapping.get(treasure, treasure)
                                parts.append(f"{island} ({treasure_rus})")
                            formatted = "; ".join(parts)
                        elif entry["formatter"] == "allies":
                            allies = {r.get('Ally') or r.get('ally', '') for r in result}
                            formatted = ", ".join(sorted(allies))
                        else:
                            try:
                                var_name = next(iter(result[0]))
                                formatted = ", ".join(str(r[var_name]) for r in result)
                            except (StopIteration, KeyError, TypeError):
                                formatted = ""
                                has_results = False
                    else:
                        try:
                            var_name = next(iter(result[0]))
                            values = [str(r[var_name]) for r in result]
                            if any(kw in query for kw in
                                   ["Где лежат", "сокровища", "сокровищ", "сундук", "золото", "артефакт",
                                    "драгоценности", "пряности"]):
                                values = [self.inv_term_mapping.get(v, v) for v in values]
                            formatted = ", ".join(values)
                        except (StopIteration, KeyError, TypeError):
                            formatted = ""
                            has_results = False
                else:
                    has_results = False
                    formatted = ""

                fmt = {
                    "input": groups[0] if groups else "",
                    "results": formatted,
                    "input0": groups[0] if len(groups) > 0 else "",
                    "input1": groups[1] if len(groups) > 1 else ""
                }

                if has_results:
                    msg = entry["success"].format(**fmt)
                else:
                    msg = entry["failure"].format(**fmt)
                return msg
        return "❓ Неизвестный запрос"

    def test_translate_term(self):
        self.assertEqual(translate_term("компас"), "compass")
        self.assertEqual(translate_term("навигация"), "navigation")
        self.assertEqual(translate_term("поиск сокровищ"), "treasure hunting")
        self.assertEqual(translate_term("артиллерия"), "artillery")
        self.assertEqual(translate_term("неизвестный_термин"), "неизвестный_термин")

    def test_owns_compass(self):
        resp = self._get_response("У кого есть компас?")
        self.assertIn("Jack Sparrow", resp)

    def test_owns_pistol(self):
        resp = self._get_response("У кого есть пистолет?")
        self.assertIn("Anne Bonny", resp)

    def test_has_skill_navigation(self):
        resp = self._get_response("Кто умеет навигация?")
        self.assertIn("Jack Sparrow", resp)
        self.assertIn("Calico Jack", resp)

    def test_has_skill_artillery(self):
        resp = self._get_response("Кто умеет артиллерия?")
        self.assertIn("Blackbeard", resp)
        self.assertIn("Mary Read", resp)

    def test_treasure_location(self):
        resp = self._get_response("Где лежат драгоценности?")
        self.assertIn("Nassau", resp)

    def test_treasure_on_island(self):
        resp = self._get_response("Какие сокровища на Port Royal?")
        self.assertIn("пряности", resp)

    def test_allies(self):
        resp = self._get_response("Кто - союзник Anne Bonny?")
        self.assertIn("Mary Read", resp)
        self.assertIn("Calico Jack", resp)

    def test_rivals(self):
        resp = self._get_response("Кто враг Blackbeard?")
        self.assertIn("Jack Sparrow", resp)
        self.assertIn("Hector Barbossa", resp)
        self.assertIn("Charles Vane", resp)

    def test_ready_for_voyage(self):
        resp = self._get_response("Какие пираты готовы к плаванию?")
        self.assertIn("Jack Sparrow", resp)
        self.assertNotIn("Calico Jack", resp)

    def test_available_treasures_for_jack(self):
        resp = self._get_response("Я - Jack Sparrow. Куда плыть за сокровищами?")
        self.assertIn("Port Royal (пряности)", resp)
        self.assertIn("Shipwreck Cove (артефакт)", resp)

    def test_danger_for_blackbeard(self):
        resp = self._get_response("Я - Blackbeard. Ждёт ли меня опасность на Port Royal?")
        self.assertIn("безопасен", resp.lower())

    def test_danger_for_jack_on_nassau(self):
        resp = self._get_response("Я - Jack Sparrow. Ждёт ли меня опасность на Devil's Anvil?")
        self.assertIn("опасность", resp.lower())

    def test_potential_allies(self):
        resp = self._get_response("Хочу найти союзника для поиска сокровищ. К кому обратиться?")
        self.assertIn("Hector Barbossa", resp)
        self.assertIn("Mary Read", resp)
        self.assertIn("Calico Jack", resp)

    def test_safe_treasure_islands_for_anne(self):
        resp = self._get_response("Какие безопасные острова с сокровищами для Anne Bonny?")
        self.assertIn("Port Royal (пряности)", resp)

    def test_no_one_uses_pistol(self):
        resp = self._get_response("Кто может использовать пистолет?")
        self.assertIn("Никто не может", resp)

    def test_charles_has_treasures(self):
        resp = self._get_response("Я - Charles Vane. Куда плыть за сокровищами?")
        self.assertIn("Port Royal", resp)
        self.assertIn("Shipwreck Cove", resp)

    def test_unknown_query(self):
        resp = self._get_response("Где спрятан священный грааль?")
        self.assertIn("Неизвестный запрос", resp)

    def test_example_queries_not_empty(self):
        self.assertGreater(len(EXAMPLE_QUERIES), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
