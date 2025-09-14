import timeit

from kmp_search import kmp_search
from rk_search import rabin_karp_search
from bm_search import boyer_moore_search


def measure_time(func, text, pattern, repeats=5):
    return timeit.timeit(lambda: func(text, pattern), number=repeats) / repeats

def main():
    # load texts
    try:
        with open('./article1.txt', encoding='utf-8') as f:
            text1 = f.read()
    except FileNotFoundError:
        print("File article1.txt not found.")
        return
    except UnicodeDecodeError:
        print("Error: Cannot decode article1.txt as UTF-8.")
        return


    try:
        with open('./article2.txt', encoding='utf-8') as f:
            text2 = f.read()
    except FileNotFoundError:
        print("File article2.txt not found.")
        return
    except UnicodeDecodeError:
        print("Error: Cannot decode article2.txt as UTF-8.")
        return

    print("Files loaded successfully.")

    # choose patterns:
    pattern_exist = "Література"
    pattern_not_exist = "mammamia"

    results = {}
    for name, text in [('Article1', text1), ('Article2', text2)]:
        results[name] = {}
        for pattern_type, pattern in [('exists', pattern_exist), ('not_exists', pattern_not_exist)]:
            results[name][pattern_type] = {
                'KMP': measure_time(kmp_search, text, pattern),
                'Rabin-Karp': measure_time(rabin_karp_search, text, pattern),
                'Boyer-Moore': measure_time(boyer_moore_search, text, pattern),
            }

    # Print or format results into Markdown table
    print("# Search Algorithm Performance Report\n")
    for name in results:
        print(f"## {name}")
        print("| Pattern Type | KMP (sec) | Rabin-Karp (sec) | Boyer-Moore (sec) |")
        print("|--------------|-----------|------------------|-------------------|")
        for pt in ['exists', 'not_exists']:
            row = results[name][pt]
            print(f"| {pt:<12} | {row['KMP']:<9.6f} | {row['Rabin-Karp']:<16.6f} | {row['Boyer-Moore']:<17.6f} |")
        print("\n")

if __name__ == "__main__":
    main()