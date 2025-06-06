def rabin_karp(input_str: str, find_str: str) -> list[int]:
    if not find_str or not input_str or len(find_str) > len(input_str):
        return []

    base = 256
    prime = 101

    m = len(find_str)
    n = len(input_str)
    find_hash = 0
    current_hash = 0
    h = 1

    result = []


    for _ in range(m - 1):
        h = (h * base) % prime

    for i in range(m):
        find_hash = (base * find_hash + ord(find_str[i])) % prime
        current_hash = (base * current_hash + ord(input_str[i])) % prime

    for i in range(n - m + 1):
        if find_hash == current_hash:
            if input_str[i:i + m] == find_str:
                result.append(i)

        if i < n - m:
            current_hash = (base * (current_hash - ord(input_str[i]) * h) + ord(input_str[i + m])) % prime
            if current_hash < 0:
                current_hash += prime

    return result



# def count_words_with_rk(text: str, n: int) -> dict:
#     text = text.lower()
#
#     short_prepositions_and_conjunctions = [
#         "в", "у", "на", "з", "зі", "до", "по", "за", "при", "для", "без", "між",
#         "над", "під", "про", "об", "від", "через", "перед",
#         "і", "та", "як", "бо", "чи", "аби", "якби", "хоч", "хай", "але", "то"
#     ]
#
#     for ch in [".", ",", "!", "?", ":", ";", "-", "(", ")", "\"", "\n", "—"]:
#         text = text.replace(ch, " ")
#
#     words = text.split()
#     unique_words = set(words)
#
#     word_count = {}
#     for word in unique_words:
#         if word in short_prepositions_and_conjunctions:
#             continue
#         indices = rabin_karp(text, word)
#         if (len(indices) < 2):
#             continue
#         word_count[word] = len(indices)
#
#
#     sorted_word_count = dict(sorted(word_count.items(), key=lambda item: item[1], reverse=True)[:n])
#
#     return sorted_word_count
#
#
# print(count_words_with_rk(text="У давні часи, коли світ був ще молодим, люди жили у гармонії з природою. Вони слухали спів птахів, відчували теплий вітер на обличчі і поважали землю, що їх годувала. Кожен ранок починався з пісень і танців, що відображали їхню радість і надію. Проте часом приходили важкі випробування — бурі, посухи та вороги. Але навіть у найтемніші часи вони не втрачали віру в добро і світло, бо знали, що кожна тінь — це лиш перехід до нового світанку. І так покоління за поколінням, вони плекали свою культуру, мову і традиції, передаючи їх своїм дітям і онукам.", n=10))
