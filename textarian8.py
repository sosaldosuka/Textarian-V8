import time
import random
import sys

def print1cool(text, delay=0.2, color=True):
    """
    Эффект 1: Пословное появление текста
    """
    words = text.split()
    current_text = ""
    
    for i in range(len(words)):
        current_text += words[i]
        if color:
            print(f"\r\033[92m{current_text}\033[0m", end='', flush=True)
        else:
            print(f"\r{current_text}", end='', flush=True)
        time.sleep(delay)
        if i < len(words) - 1:
            current_text += " "
            if color:
                print(f"\r\033[92m{current_text}\033[0m", end='', flush=True)
            else:
                print(f"\r{current_text}", end='', flush=True)
            time.sleep(delay)
    
    print()

def print2cool(text, delay=0.07, color=True):
    """
    Эффект 2: Посимвольное появление текста
    """
    current_text = ""
    
    for char in text:
        current_text += char
        if color:
            print(f"\r\033[96m{current_text}\033[0m", end='', flush=True)
        else:
            print(f"\r{current_text}", end='', flush=True)
        time.sleep(delay)
    
    print()

def print3cool(text, delay=0.08, color=True):
    """
    Эффект 3: Появление через случайные символы (эффект матрицы)
    """
    chars = "!@#$%^&*()_+{}|:<>?~`-=[]\\;',./"
    displayed_text = ""
    final_text = ""
    
    words = text.split()
    
    for word_index, word in enumerate(words):
        if word_index > 0:
            final_text += " "
            if len(displayed_text) < len(final_text):
                displayed_text += " "
        
        for char_index, target_char in enumerate(word):
            full_word = word[:char_index+1]
            
            for _ in range(3):
                noise = ''.join(random.choice(chars) for _ in range(len(full_word)))
                preview = final_text + noise
                if color:
                    print(f"\r\033[93m{preview}\033[0m", end='', flush=True)
                else:
                    print(f"\r{preview}", end='', flush=True)
                time.sleep(delay/3)
            
            final_text += target_char
            if color:
                print(f"\r\033[92m{final_text}\033[0m", end='', flush=True)
            else:
                print(f"\r{final_text}", end='', flush=True)
            time.sleep(delay)
    
    print()

def print4cool(text, delay=0.07, color=True):
    """
    Эффект 4: Печатная машинка с мигающим курсором
    """
    colors = [91, 92, 93, 94, 95, 96]
    cursor_state = 0
    
    for i, char in enumerate(text):
        if color:
            col = colors[i % len(colors)]
            print(f"\033[{col}m{char}\033[0m", end='', flush=True)
        else:
            print(char, end='', flush=True)
        time.sleep(delay)
        
        if i == len(text)-1:
            for _ in range(5):
                if cursor_state % 2 == 0:
                    print("\033[5m_\033[0m", end='', flush=True)
                else:
                    print("\b \b", end='', flush=True)
                cursor_state += 1
                time.sleep(0.2)
    
    print()

def print5cool(text, delay=0.07, color=True):
    """
    Эффект 5: Волновое появление (слева направо волной)
    """
    visible = [' ' for _ in range(len(text))]
    wave_length = 3
    
    for start_pos in range(-wave_length, len(text) + wave_length):
        visible = [' ' for _ in range(len(text))]
        
        for i in range(len(text)):
            if start_pos - wave_length <= i <= start_pos:
                visible[i] = text[i]
        
        output = ''.join(visible)
        if color:
            print(f"\r\033[95m{output}\033[0m", end='', flush=True)
        else:
            print(f"\r{output}", end='', flush=True)
        time.sleep(delay)
    
    if color:
        print(f"\r\033[92m{text}\033[0m")
    else:
        print(f"\r{text}")

def print6cool(text, delay=0.1, color=True):
    """
    Эффект 6: Дождь из букв (вертикальное падение)
    """
    for _ in range(15):
        line = []
        for char in text:
            if random.random() > 0.7:
                line.append(random.choice("abcdefghijklmnopqrstuvwxyz"))
            else:
                line.append(" ")
        if color:
            print(f"\r\033[90m{''.join(line)}\033[0m", end='', flush=True)
        else:
            print(f"\r{''.join(line)}", end='', flush=True)
        time.sleep(delay/2)
    
    result = ""
    for char in text:
        result += char
        if color:
            print(f"\r\033[92m{result}\033[0m", end='', flush=True)
        else:
            print(f"\r{result}", end='', flush=True)
        time.sleep(delay)
    print()

def print7cool(text, delay=0.08, color=True):
    """
    Эффект 7: Печать задом наперёд (реверс)
    """
    reversed_text = text[::-1]
    result = ""
    
    for char in reversed_text:
        result = char + result
        if color:
            print(f"\r\033[93m{result}\033[0m", end='', flush=True)
        else:
            print(f"\r{result}", end='', flush=True)
        time.sleep(delay)
    print()

def print8cool(text, delay=0.05, color=True):
    """
    Эффект 8: Мигающий текст (появление/исчезновение)
    """
    colors = [91, 92, 93, 94, 95, 96]
    
    for blink in range(4):
        if blink % 2 == 0:
            if color:
                print(f"\r\033[{colors[blink % len(colors)]}m{text}\033[0m", end='', flush=True)
            else:
                print(f"\r{text}", end='', flush=True)
        else:
            print(f"\r{' ' * len(text)}", end='', flush=True)
        time.sleep(delay * 3)
    
    if color:
        print(f"\r\033[92m{text}\033[0m")
    else:
        print(f"\r{text}")

def print9cool(text, delay=0.07, color=True):
    """
    Эффект 9: Печать с двух сторон (эффект палиндрома)
    """
    left = 0
    right = len(text) - 1
    
    temp_text = [" "] * len(text)
    
    while left <= right:
        if left == right:
            temp_text[left] = text[left]
        else:
            temp_text[left] = text[left]
            temp_text[right] = text[right]
        
        result = "".join(temp_text)
        if color:
            print(f"\r\033[96m{result}\033[0m", end='', flush=True)
        else:
            print(f"\r{result}", end='', flush=True)
        
        left += 1
        right -= 1
        time.sleep(delay)
    
    print()

def print10cool(text, delay=0.06, color=True):
    """
    Эффект 10: Эффект бегущей строки (маятник)
    """
    width = 40
    space = 0
    direction = 1
    
    for _ in range(30):
        if len(text) + space <= width:
            line = " " * space + text
        else:
            line = " " * space + text[:width - space]
        
        if color:
            color_code = 91 + (abs(space) % 6)
            print(f"\r\033[{color_code}m{line:<{width}}\033[0m", end='', flush=True)
        else:
            print(f"\r{line:<{width}}", end='', flush=True)
        
        space += direction
        if space >= width - len(text):
            direction = -1
        elif space <= 0:
            direction = 1
        
        time.sleep(delay)
    
    if color:
        print(f"\r\033[92m{text:^40}\033[0m")
    else:
        print(f"\r{text:^40}")

def print11cool(text, delay=0.05, color=True):
    """
    Эффект 11: Эффект пишущей машинки (с тире в конце)
    """
    result = ""
    for i, char in enumerate(text):
        result += char
        if color:
            print(f"\r\033[92m{result}\033[0m", end='', flush=True)
        else:
            print(f"\r{result}", end='', flush=True)
        time.sleep(delay)
        
        if i < len(text) - 1:
            if color:
                print(f"\033[93m|\033[0m", end='', flush=True)
            else:
                print("|", end='', flush=True)
            time.sleep(delay/2)
            print("\b \b", end='', flush=True)
    print()

def print12cool(text, delay=0.08, color=True):
    """
    Эффект 12: Эффект "Голографический" (копии текста)
    """
    offsets = [0, 1, 2, 1, 0, -1, -2, -1, 0]
    for offset in offsets:
        lines = []
        for i in range(abs(offset) + 1):
            if offset > 0:
                line = " " * (offset * 2) + text
            elif offset < 0:
                line = " " * (abs(offset) * 2) + text
            else:
                line = text
            if color and i > 0:
                lines.append(f"\033[90m{line}\033[0m")
            elif color:
                lines.append(f"\033[96m{line}\033[0m")
            else:
                lines.append(line)
        
        print("\r" + "\n".join(lines), end='', flush=True)
        time.sleep(delay)
        print("\r" + " " * 50 + "\r", end='', flush=True)
    if color:
        print(f"\033[92m{text}\033[0m")
    else:
        print(text)

def print13cool(text, delay=0.1, color=True):
    """
    Эффект 13: Эффект "Снегопад" (буквы падают в случайном порядке)
    """
    positions = list(range(len(text)))
    result = [" "] * len(text)
    
    random.shuffle(positions)
    
    for pos in positions:
        result[pos] = text[pos]
        output = "".join(result)
        if color:
            rand_color = random.choice([91, 92, 93, 94, 95, 96])
            print(f"\r\033[{rand_color}m{output}\033[0m", end='', flush=True)
        else:
            print(f"\r{output}", end='', flush=True)
        time.sleep(delay)
    print()

def print14cool(text, delay=0.06, color=True):
    """
    Эффект 14: Эффект "Терминал" (построчный вывод с рамкой)
    """
    width = len(text) + 4
    border = "+" + "-" * width + "+"
    
    if color:
        print(f"\033[94m{border}\033[0m")
    else:
        print(border)
    
    result = ""
    for char in text:
        result += char
        if color:
            print(f"\r\033[92m| {result:<{width-2}} |\033[0m", end='', flush=True)
        else:
            print(f"\r| {result:<{width-2}} |", end='', flush=True)
        time.sleep(delay)
    print()
    
    if color:
        print(f"\033[94m{border}\033[0m")
    else:
        print(border)

def print15cool(text, delay=0.1, color=True):
    """
    Эффект 15: Эффект "Секретный код" (цифры и буквы)
    """
    chars = "0123456789ABCDEF"
    result = ""
    
    for target_char in text:
        for _ in range(8):
            fake_char = random.choice(chars)
            preview = result + fake_char
            if color:
                print(f"\r\033[93m{preview}\033[0m", end='', flush=True)
            else:
                print(f"\r{preview}", end='', flush=True)
            time.sleep(delay/4)
        
        result += target_char
        if color:
            print(f"\r\033[92m{result}\033[0m", end='', flush=True)
        else:
            print(f"\r{result}", end='', flush=True)
        time.sleep(delay)
    print()

def print16cool(text, delay=0.15, color=True):
    """
    Эффект 16: Эффект "Расширение" (буквы увеличиваются)
    """
    for i in range(1, len(text) + 1):
        part = text[:i]
        if color:
            sizes = ["░", "▒", "▓", "█"]
            for size in sizes:
                print(f"\r\033[92m{size * len(part)}\033[0m", end='', flush=True)
                time.sleep(delay/4)
            print(f"\r\033[92m{part}\033[0m", end='', flush=True)
        else:
            print(f"\r{part}", end='', flush=True)
        time.sleep(delay)
    print()

def print17cool(text, delay=0.07, color=True):
    """
    Эффект 17: Эффект "Змейка" (буквы извиваются)
    """
    symbols = ["~", "≈", "∼", "∿"]
    result = ""
    
    for i, char in enumerate(text):
        result += char
        tail = "".join(random.choice(symbols) for _ in range(3))
        
        if color:
            snake_color = 92 + (i % 4)
            print(f"\r\033[{snake_color}m{result}{tail}\033[0m", end='', flush=True)
        else:
            print(f"\r{result}{tail}", end='', flush=True)
        time.sleep(delay)
    
    if color:
        print(f"\r\033[92m{text}\033[0m")
    else:
        print(f"\r{text}")

def print18cool(text, delay=0.1, color=True):
    """
    Эффект 18: Эффект "Неоновая вывеска" (мигание с разными цветами)
    """
    colors = [91, 93, 92, 96, 94, 95]
    
    for _ in range(3):
        for col in colors:
            if color:
                print(f"\r\033[{col}m{text}\033[0m", end='', flush=True)
            else:
                print(f"\r{text}", end='', flush=True)
            time.sleep(delay)
        
        for i in range(90, 97):
            if color:
                print(f"\r\033[{i}m{text}\033[0m", end='', flush=True)
            else:
                print(f"\r{text}", end='', flush=True)
            time.sleep(delay/5)
    
    if color:
        print(f"\r\033[92m{text}\033[0m")
    else:
        print(f"\r{text}")

def print19cool(text, delay=0.04, color=True):
    """
    Эффект 19: Эффект "Сканер" (бегущая полоска)
    """
    result = ""
    
    for i in range(len(text)):
        result += text[i]
        scan_line = " " * i + "^" + " " * (len(text) - i - 1)
        
        if color:
            print(f"\r\033[92m{result}\033[0m", end='', flush=True)
            print(f"\n\r\033[93m{scan_line}\033[0m", end='', flush=True)
        else:
            print(f"\r{result}", end='', flush=True)
            print(f"\n\r{scan_line}", end='', flush=True)
        
        time.sleep(delay)
        print("\033[F\033[K", end='', flush=True)
    
    print("\033[K", end='', flush=True)
    if color:
        print(f"\r\033[92m{text}\033[0m")
    else:
        print(f"\r{text}")

def print20cool(text, delay=0.1, color=True):
    """
    Эффект 20: Эффект "Взрыв" (буквы разлетаются и собираются)
    """
    for i in range(10, 0, -1):
        spaces = " " * i
        if color:
            print(f"\r\033[91m{spaces}{text}\033[0m", end='', flush=True)
        else:
            print(f"\r{spaces}{text}", end='', flush=True)
        time.sleep(delay/2)
    
    for i in range(0, 11):
        spaces = " " * i
        if color:
            print(f"\r\033[92m{spaces}{text}\033[0m", end='', flush=True)
        else:
            print(f"\r{spaces}{text}", end='', flush=True)
        time.sleep(delay/2)
    
    print()

def print21cool(text, delay=0.08, color=True):
    """
    Эффект 21: Перемешивание букв
    "дед макар" -> "дде аакрм" -> "дед макар"
    """
    words = text.split()
    shuffled_words = []
    
    for word in words:
        chars = list(word)
        random.shuffle(chars)
        shuffled_words.append(''.join(chars))
    
    shuffled_text = ' '.join(shuffled_words)
    if color:
        print(f"\r\033[91m{shuffled_text}\033[0m", end='', flush=True)
    else:
        print(f"\r{shuffled_text}", end='', flush=True)
    time.sleep(delay * 2)
    
    current_words = [list(word) for word in shuffled_words]
    original_words = [list(word) for word in words]
    
    all_positions = []
    for wi, word in enumerate(original_words):
        for ci in range(len(word)):
            all_positions.append((wi, ci))
    
    random.shuffle(all_positions)
    
    for wi, ci in all_positions:
        if current_words[wi][ci] != original_words[wi][ci]:
            current_words[wi][ci] = original_words[wi][ci]
            display = ' '.join(''.join(w) for w in current_words)
            if color:
                rand_c = random.choice([92, 93, 94, 95, 96])
                print(f"\r\033[{rand_c}m{display}\033[0m", end='', flush=True)
            else:
                print(f"\r{display}", end='', flush=True)
            time.sleep(delay)
    
    print()
    if color:
        print(f"\r\033[92m{text}\033[0m")
    else:
        print(f"\r{text}")

def print22cool(text, delay=0.08, color=True):
    """
    Эффект 22: Растяжка - добавляет пробелы между буквами
    "библиотека крутая" -> "б и б л и о т е к а   к р у т а я"
    """
    words = text.split()
    max_spaces = 5
    
    # Фаза 1: Растягиваем (увеличиваем пробелы)
    for spaces in range(1, max_spaces + 1):
        result_words = []
        for word in words:
            spaced_word = (' ' * spaces).join(list(word))
            result_words.append(spaced_word)
        result = ' '.join(result_words)
        
        if color:
            color_code = 91 + (spaces % 3)
            print(f"\r\033[{color_code}m{result}\033[0m", end='', flush=True)
        else:
            print(f"\r{result}", end='', flush=True)
        time.sleep(delay)
    
    # Фаза 2: Сужаем обратно
    for spaces in range(max_spaces - 1, 0, -1):
        result_words = []
        for word in words:
            spaced_word = (' ' * spaces).join(list(word))
            result_words.append(spaced_word)
        result = ' '.join(result_words)
        
        if color:
            color_code = 92 + (spaces % 3)
            print(f"\r\033[{color_code}m{result}\033[0m", end='', flush=True)
        else:
            print(f"\r{result}", end='', flush=True)
        time.sleep(delay)
    
    # Фаза 3: Нормальный текст
    if color:
        print(f"\r\033[92m{text}\033[0m")
    else:
        print(f"\r{text}")

# ========== ДЕМОНСТРАЦИЯ ВСЕХ 22 ЭФФЕКТОВ ==========
if __name__ == "__main__":
    test_text = "дед макар подох налево"
    
    print("=" * 60)
    print("🎨 22 ЭФФЕКТА TEXTARIAN_V2 🎨")
    print("=" * 60)
    
    all_effects = [
        (print1cool, "1. Пословное появление"),
        (print2cool, "2. Посимвольное появление"),
        (print3cool, "3. Матричный эффект"),
        (print4cool, "4. Печатная машинка"),
        (print5cool, "5. Волновое появление"),
        (print6cool, "6. Дождь из букв"),
        (print7cool, "7. Печать задом наперёд"),
        (print8cool, "8. Мигающий текст"),
        (print9cool, "9. С двух сторон"),
        (print10cool, "10. Бегущая строка"),
        (print11cool, "11. Пишущая машинка"),
        (print12cool, "12. Голографический"),
        (print13cool, "13. Снегопад"),
        (print14cool, "14. Терминал"),
        (print15cool, "15. Секретный код"),
        (print16cool, "16. Расширение"),
        (print17cool, "17. Змейка"),
        (print18cool, "18. Неоновая вывеска"),
        (print19cool, "19. Сканер"),
        (print20cool, "20. Взрыв"),
        (print21cool, "21. Перемешивание"),
        (print22cool, "22. Растяжка")
    ]
    
    for func, name in all_effects:
        print(f"\n📌 {name}")
        print("-" * 40)
        func(test_text, delay=0.04)
        time.sleep(0.5)
        print("\n")
    
    print("=" * 60)
    print("✨ ГОТОВО! 22 ЭФФЕКТА ЗАГРУЖЕНЫ ✨")
    print("=" * 60)