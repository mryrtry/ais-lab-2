import json
import os
import re
from swiplserver import PrologMQI, create_posix_path

with open("config.json", "r", encoding="utf-8") as f:
    CONFIG = json.load(f)

TERM_MAPPING = CONFIG["term_mapping"]
PATTERNS = CONFIG["patterns"]

EXAMPLE_QUERIES = [
    "Кто из пиратов - капитан 'The Black Pearl'?",
    "Какие пираты находятся на Port Royal?",
    "Кто умеет ремонт корабля?",
    "У кого есть карта?",
    "Где лежат золото?",
    "Какие острова безопасны для Jack Sparrow?",
    "Кто враг Blackbeard?",
    "Кто - союзник Anne Bonny?",
    "Какие пираты готовы к плаванию?",
    "На каких островах есть сокровища?",
    "Какие острова прокляты?",
    "Какой корабль пришвартован в Nassau?",
    "Есть ли на Tortuga другие пираты?",
    "Кто не умеет навигация?",
    "Где находится Charles Vane?",
    "Какие сокровища на Devil's Anvil?",
    "Кто - потенциальный союзник Jack Sparrow?",
    "Есть ли у Anne Bonny доступ к сокровищам?",
    "Какой корабль хорошо укомплектован?",
    "Кто может использовать компас?",
    "Кто может использовать инструменты?",
    "Я - Jack Sparrow. Куда плыть за сокровищами?",
    "Я - Blackbeard. Ждёт ли меня опасность на Port Royal?",
    "Хочу найти союзника для поиска сокровищ. К кому обратиться?",
    "Какие безопасные острова с сокровищами для Anne Bonny?",
    "Кто готов к плаванию и может атаковать корабли?"
]


def translate_term(term: str) -> str:
    term = term.strip().lower()
    return TERM_MAPPING.get(term, term.replace(" ", "_"))


def process_query(user_input: str, prolog) -> bool:
    user_input = user_input.strip()
    for entry in PATTERNS:
        match = re.fullmatch(entry["regex"], user_input, re.IGNORECASE)
        if match:
            groups = match.groups()
            translated_args = []
            do_translate = entry.get("translate", False)

            for g in groups:
                clean_g = g.strip()
                if do_translate:
                    prolog_term = translate_term(clean_g)
                else:
                    prolog_term = clean_g
                safe_term = prolog_term.replace("'", "''")
                translated_args.append(safe_term)

            try:
                query = entry["query_template"].format(*translated_args)
            except Exception as e:
                print(f"❌ Ошибка формирования запроса: {e}")
                return True

            try:
                result = prolog.query(query)
            except Exception as e:
                print(f"❌ Ошибка Prolog: {e}")
                return True

            # === ОБРАБОТКА РЕЗУЛЬТАТА ===
            if isinstance(result, bool):
                has_results = result
                values = []
            elif result and isinstance(result, list):
                has_results = True
                try:
                    var_name = next(iter(result[0]))
                    values = [str(r[var_name]) for r in result]
                except (StopIteration, KeyError, TypeError):
                    values = []
                    has_results = False
            else:
                has_results = False
                values = []

            orig_inputs = [g.strip() for g in groups]
            fmt = {
                "input": orig_inputs[0] if orig_inputs else "",
                "results": ", ".join(values) if values else ""
            }
            for i, inp in enumerate(orig_inputs):
                fmt[f"input{i}"] = inp

            msg = (entry["success"] if has_results else entry["failure"]).format(**fmt)
            print("✅", msg)
            return True
    return False


def main():
    print("\n🏴‍☠️ Пиратская Рекомендательная Система")
    print("\nПримеры запросов:")
    for q in EXAMPLE_QUERIES:
        print(f" - {q}")
    print("\nВведите 'exit', чтобы выйти.\n")

    with PrologMQI() as mqi:
        with mqi.create_thread() as prolog:
            kb_path = create_posix_path(os.path.abspath("pirate_kb.pl"))
            prolog.query(f'consult("{kb_path}")')

            while True:
                try:
                    inp = input("⚓> ").strip()
                except EOFError:
                    break
                if inp.lower() in {"exit", "quit"}:
                    print("До встречи, капитан!")
                    break
                if inp and not process_query(inp, prolog):
                    print("❓ Неизвестный запрос. Используйте примеры выше.")


if __name__ == "__main__":
    main()