# How AI Actually Works - all lessons and mini-simulations
from browser import document, window
import random

# only touch saved data when the browser allows it
CAN_SAVE = window.navigator.cookieEnabled
if CAN_SAVE:
    from browser.local_storage import storage

LAST = 19
UPPER = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
LOWER = "abcdefghijklmnopqrstuvwxyz"


# ---------- small helpers ----------
def button(name, label):
    return "<button id='" + name + "'>" + label + "</button>"


def slider(name, label, low, high, value):
    text = "<label>" + label + ": <b id='" + name + "_v'>" + str(value) + "</b></label>"
    text += "<input type='range' id='" + name + "' min='" + str(low) + "'"
    text += " max='" + str(high) + "' value='" + str(value) + "'>"
    return text


def bar(label, percent):
    text = "<div class='row'><span class='name'>" + label + "</span>"
    text += "<span class='track'><span class='fill' style='width:" + str(round(percent)) + "%'></span></span>"
    text += "<span class='num'>" + str(round(percent)) + "%</span></div>"
    return text


def read(name):
    value = int(document[name].value)
    document[name + "_v"].text = str(value)
    return value


def show(name, text):
    document[name].html = text


def on(name, kind, function):
    document[name].bind(kind, function)


def put(name, value):
    document["bar"].attrs["data-" + name] = str(value)


def get(name):
    return document["bar"].attrs["data-" + name]


def number_of(name):
    return int(get(name))


def add(name, amount):
    put(name, number_of(name) + amount)


def length(text):
    count = 0
    for letter in text:
        count += 1
    return count


def char_at(text, spot):
    count = 0
    for letter in text:
        if count == spot:
            return letter
        count += 1
    return ""


def contains(message, word):
    size = length(word)
    for start in range(length(message) - size + 1):
        same = True
        for k in range(size):
            if char_at(message, start + k) != char_at(word, k):
                same = False
                break
        if same:
            return True
    return False


def small(letter):
    spot = 0
    for big in UPPER:
        if big == letter:
            return char_at(LOWER, spot)
        spot += 1
    return letter


def lowercase(text):
    result = ""
    for letter in text:
        result += small(letter)
    return result


def safe(text):
    result = ""
    for letter in text:
        if letter == "&":
            result += "&amp;"
        elif letter == "<":
            result += "&lt;"
        elif letter == ">":
            result += "&gt;"
        else:
            result += letter
    return result


def save(key, value):
    if CAN_SAVE:
        storage["ai_" + key] = str(value)


def load(key, other):
    if CAN_SAVE:
        return storage.get("ai_" + key, other)
    return other


def mission(key, text):
    box = "<div id='mission' class='mission"
    if get("star_" + key) == "1":
        box += " done'><span id='mstar'>&#9733; Challenge complete: </span>"
    else:
        box += "'><span id='mstar'>&#9734; Challenge: </span>"
    return box + text + "</div>"


def win(key):
    if get("star_" + key) != "1":
        put("star_" + key, 1)
        add("stars", 1)
        save("star_" + key, 1)
        count_stars()
        confetti()
    document["mission"].class_name = "mission done"
    document["mstar"].html = "&#9733; Challenge complete: "


def mission_key(number):
    if number == 0:
        return "isai"
    if number == 1:
        return "rules"
    if number == 2:
        return "pixel"
    if number == 3:
        return "fruit"
    if number == 4:
        return "guess"
    if number == 5:
        return "lab"
    if number == 6:
        return "token"
    if number == 7:
        return "map"
    if number == 8:
        return "neuron"
    if number == 9:
        return "net"
    if number == 10:
        return "train"
    if number == 11:
        return "attend"
    if number == 12:
        return "coach"
    if number == 13:
        return "heat"
    if number == 14:
        return "myth"
    if number == 15:
        return "quiz"


def load_stars():
    put("stars", 0)
    for number in range(16):
        key = mission_key(number)
        put("star_" + key, load("star_" + key, "0"))
        if get("star_" + key) == "1":
            add("stars", 1)


def more(title, text):
    return "<details><summary>" + title + "</summary><p>" + text + "</p></details>"


def chapter_name(number):
    if number == 0:
        return "Start"
    elif number == 1:
        return "Is it AI?"
    elif number == 2:
        return "Rules or learning?"
    elif number == 3:
        return "Pictures are numbers"
    elif number == 4:
        return "Learning from examples"
    elif number == 5:
        return "The guessing game"
    elif number == 6:
        return "Build a language model"
    elif number == 7:
        return "Tokens"
    elif number == 8:
        return "Meaning map"
    elif number == 9:
        return "One neuron"
    elif number == 10:
        return "A tiny network"
    elif number == 11:
        return "Training"
    elif number == 12:
        return "Attention"
    elif number == 13:
        return "You are the trainer"
    elif number == 14:
        return "Creativity dial"
    elif number == 15:
        return "Confident and wrong"
    elif number == 16:
        return "Myth or fact"
    elif number == 17:
        return "Final quiz"
    return "The big picture"


def part(number):
    if number == 0:
        return "Welcome"
    elif number <= 4:
        return "Part 1: The basics"
    elif number <= 12:
        return "Part 2: Inside a chatbot"
    elif number <= 15:
        return "Part 3: Behavior"
    return "Part 4: Show what you know"


# ---------- look and feel ----------
def icon(number):
    if number == 1:
        return "&#129302;"
    elif number == 2:
        return "&#128295;"
    elif number == 3:
        return "&#128444;&#65039;"
    elif number == 4:
        return "&#127820;"
    elif number == 5:
        return "&#128302;"
    elif number == 6:
        return "&#9997;&#65039;"
    elif number == 7:
        return "&#9986;&#65039;"
    elif number == 8:
        return "&#128506;&#65039;"
    elif number == 9:
        return "&#9889;"
    elif number == 10:
        return "&#128376;&#65039;"
    elif number == 11:
        return "&#127919;"
    elif number == 12:
        return "&#128064;"
    elif number == 13:
        return "&#128077;"
    elif number == 14:
        return "&#127777;&#65039;"
    elif number == 15:
        return "&#127917;"
    elif number == 16:
        return "&#129300;"
    elif number == 17:
        return "&#127942;"
    elif number == 18:
        return "&#128506;&#65039;"
    return "&#128075;"


def page_key(number):
    if number == 1:
        return "isai"
    elif number == 2:
        return "rules"
    elif number == 3:
        return "pixel"
    elif number == 4:
        return "fruit"
    elif number == 5:
        return "guess"
    elif number == 6:
        return "lab"
    elif number == 7:
        return "token"
    elif number == 8:
        return "map"
    elif number == 9:
        return "neuron"
    elif number == 10:
        return "net"
    elif number == 11:
        return "train"
    elif number == 12:
        return "attend"
    elif number == 13:
        return "coach"
    elif number == 14:
        return "heat"
    elif number == 16:
        return "myth"
    elif number == 17:
        return "quiz"
    return ""


def banner(number):
    if number == 0:
        show("banner", "")
        return
    text = "<div class='banner'><span class='badge'>" + icon(number) + "</span>"
    text += "<span><span class='eyebrow'>" + part(number) + "</span>"
    text += "<span class='count'>Chapter " + str(number) + " of " + str(LAST - 1) + "</span></span></div>"
    show("banner", text)


def count_stars():
    document["pill"].html = "&#9733; " + get("stars") + "<small>/16</small>"


def confetti():
    bits = ""
    for i in range(70):
        bits += "<i class='f" + str(i % 5) + "' style='left:" + str(random.randint(0, 99)) + "%;"
        bits += "animation-delay:" + str(random.randint(0, 40) / 100) + "s;"
        bits += "animation-duration:" + str(random.randint(14, 26) / 10) + "s'></i>"
    show("fx", bits)


def hero():
    svg = "<svg class='hero' viewBox='0 0 320 190'>"
    for a in range(3):
        for b in range(4):
            y1 = 45 + a * 50
            y2 = 20 + b * 50
            svg += "<line class='wire' x1='45' y1='" + str(y1) + "' x2='160' y2='" + str(y2) + "'/>"
    for b in range(4):
        for c in range(2):
            svg += "<line class='wire late' x1='160' y1='" + str(20 + b * 50) + "' x2='275' y2='" + str(70 + c * 50) + "'/>"
    for a in range(3):
        svg += "<circle class='node one' cx='45' cy='" + str(45 + a * 50) + "' r='13'/>"
    for b in range(4):
        svg += "<circle class='node two' cx='160' cy='" + str(20 + b * 50) + "' r='13'/>"
    for c in range(2):
        svg += "<circle class='node three' cx='275' cy='" + str(70 + c * 50) + "' r='16'/>"
    return svg + "</svg>"


# ---------- start and menu ----------
def start_page():
    text = hero()
    text += "<p class='eyebrow center'>An interactive field trip</p>"
    text += "<h1>How AI <em>actually</em> works</h1>"
    text += "<p class='big center'>Start at \"what even is AI?\" and finish inside a chatbot. No math degree needed.</p>"
    text += "<div class='stats'><div><b>18</b>chapters</div><div><b>16</b>stars to earn</div><div><b>~15</b>minutes</div></div>"
    text += button("menu2", "Browse chapters")
    text += "<p class='note center'>Your place and stars are saved on this device. The simulations are tiny toys that show the ideas real systems use.</p>"
    return text


def show_menu():
    text = "<h2>Chapters</h2><p class='note'>Jump anywhere. A gold star marks a finished challenge.</p>"
    for number in range(LAST):
        if part(number) != part(number - 1) and number > 0:
            text += "<h3>" + part(number) + "</h3>"
        star = ""
        key = page_key(number)
        if key != "":
            if get("star_" + key) == "1":
                star = "<span class='won'>&#9733;</span>"
            else:
                star = "<span class='todo'>&#9734;</span>"
        text += "<button class='item tile' id='c" + str(number) + "' value='" + str(number) + "'>"
        text += "<span class='mini'>" + icon(number) + "</span><span class='name2'>" + chapter_name(number) + "</span>" + star + "</button>"
    text += button("wipe", "Erase my stars")
    show("banner", "")
    show("app", text)
    document["where"].text = "Chapters"
    for number in range(LAST):
        on("c" + str(number), "click", jump)
    on("wipe", "click", wipe)
    document["scroll"].scrollTop = 0


def menu_page(event):
    show_menu()


def jump(event):
    put("page", event.currentTarget.value)
    draw()


def wipe(event):
    for number in range(16):
        save("star_" + mission_key(number), 0)
    load_stars()
    count_stars()
    show_menu()


# ---------- is it AI ----------


def isai_page():
    put("thing", 1)
    put("sort_right", 0)
    text = "<h2>Is it AI?</h2>"
    text += "<p><b>AI</b> (artificial intelligence) is software doing jobs that seem to need smarts: recognizing faces, understanding speech, writing. Most modern AI <b>learns from examples</b>.</p>"
    text += "<p>Sort these. Does it learn from examples?</p><div id='sort'></div>"
    text += mission("isai", "Sort all four correctly.")
    return text


def show_thing():
    thing = number_of("thing")
    sort_right = number_of("sort_right")
    if thing > 4:
        text = "<p class='big'>You got " + str(sort_right) + " of 4.</p>" + button("again", "Try again")
        show("sort", text)
        on("again", "click", sort_again)
        if sort_right == 4:
            win("isai")
        return
    if thing == 1:
        name = "&#129518; A basic calculator"
    elif thing == 2:
        name = "&#128231; A spam filter that improves when you report junk"
    elif thing == 3:
        name = "&#128161; A light switch"
    else:
        name = "&#128248; A photo app that finds every picture of your dog"
    show("sort", "<div class='card'>" + name + "</div>" + button("yes", "Learns: AI") + button("no", "Fixed rules") + "<div id='why'></div>")
    on("yes", "click", say_yes)
    on("no", "click", say_no)


def judge(said_ai):
    thing = number_of("thing")
    is_ai = thing == 2 or thing == 4
    if thing == 1:
        why = "A person wrote exact steps for arithmetic. It never learns."
    elif thing == 2:
        why = "Your reports are new examples, so it keeps adjusting."
    elif thing == 3:
        why = "On or off. No examples involved."
    else:
        why = "Nobody can write rules for every dog photo, so it learned from many."
    if said_ai == is_ai:
        add("sort_right", 1)
        text = "<p class='good'>Yes! " + why + "</p>"
    else:
        text = "<p class='bad'>Not quite. " + why + "</p>"
    document["yes"].disabled = True
    document["no"].disabled = True
    show("why", text + button("onward", "Next one"))
    on("onward", "click", next_thing)


def say_yes(event):
    judge(True)


def say_no(event):
    judge(False)


def next_thing(event):
    add("thing", 1)
    show_thing()


def sort_again(event):
    put("thing", 1)
    put("sort_right", 0)
    show_thing()


# ---------- rules versus learning ----------
def rules_page():
    text = "<h2>Rules or learning?</h2>"
    text += "<p>The old way: a person writes rules. Try it. Block any message that contains your secret word.</p>"
    text += "<input type='text' id='rule' value='free' maxlength='20'><div id='inbox'></div>"
    text += "<p>Spammers just change the spelling. Writing a rule for every trick never ends, so modern filters <b>learn</b> the patterns from thousands of messages people marked as junk.</p>"
    text += mission("rules", "Find one word that blocks all 3 spam messages and keeps all 3 real ones.")
    return text


def judge_mail(message, spam, word):
    blocked = word != "" and contains(lowercase(message), word)
    return blocked == spam


def mail(message, spam, word):
    blocked = word != "" and contains(lowercase(message), word)
    if judge_mail(message, spam, word):
        mark = "good'>&#10003; "
    else:
        mark = "bad'>&#10007; "
    if blocked:
        where = "blocked"
    else:
        where = "inbox"
    return "<div class='mail'><span class='" + mark + where + "</span> " + message + "</div>"


def message_text(number):
    if number == 1:
        return "FREE phone!!! Click now"
    elif number == 2:
        return "Are you free for lunch?"
    elif number == 3:
        return "Fr33 gift card, click here"
    elif number == 4:
        return "Practice moved to 5pm"
    elif number == 5:
        return "You WON! Click to claim"
    return "Grandma sent a photo"


def update_rules():
    word = ""
    for letter in document["rule"].value:
        if letter != " ":
            word += small(letter)
    text = ""
    caught = 0
    for number in range(1, 7):
        spam = number % 2 == 1
        text += mail(message_text(number), spam, word)
        if judge_mail(message_text(number), spam, word):
            caught += 1
    show("inbox", text + "<p><b>" + str(caught) + " of 6 handled correctly</b></p>")
    if caught == 6:
        win("rules")


def check_rule(event):
    update_rules()


# ---------- pictures are numbers ----------


def pixel_page():
    text = "<h2>Pictures are numbers</h2>"
    text += "<p>A computer sees a picture as a grid of numbers. Tap squares to draw an X, an O or a plus sign. Filled is 1, empty is 0.</p>"
    text += "<div class='pixels'>"
    for i in range(25):
        text += "<button id='p" + str(i) + "' value='" + str(i) + "'>0</button>"
    text += "</div>" + button("clear", "Clear") + "<div id='out'></div>"
    text += "<p>This toy counts how many squares match each stored shape. Real image AI learns its own patterns, such as edges and curves, so a shifted or wobbly drawing still works.</p>"
    text += mission("pixel", "Draw something the AI is 100% sure is an X.")
    return text


def match(shape):
    same = 0
    spot = 0
    for want in shape:
        if document["p" + str(spot)].text == want:
            same += 1
        spot += 1
    return same * 4


def look():
    filled = 0
    for i in range(25):
        cell = document["p" + str(i)]
        if cell.text == "1":
            cell.class_name = "on"
            filled += 1
        else:
            cell.class_name = ""
    if filled == 0:
        show("out", "<p class='note'>Waiting for a drawing...</p>")
        return
    x_score = match("1000101010001000101010001")
    text = "<p>How well each shape matches:</p>" + bar("X", x_score)
    text += bar("O", match("0111010001100011000101110"))
    text += bar("plus", match("0010000100111110010000100"))
    show("out", text)
    if x_score == 100:
        win("pixel")


def paint(event):
    cell = event.currentTarget
    if cell.text == "0":
        cell.text = "1"
    else:
        cell.text = "0"
    look()


def clear_grid(event):
    for i in range(25):
        document["p" + str(i)].text = "0"
    look()


# ---------- learning from examples ----------


def fruit_page():
    text = "<h2>Learning from examples</h2>"
    text += "<p>Let's teach a computer fruit. Set the sliders to describe a fruit, then <b>label</b> it. Labeled examples are called <b>training data</b>.</p>"
    text += slider("length", "Length", 0, 100, 25) + slider("yellow", "Yellowness", 0, 100, 20)
    text += button("apple", "&#127822; It's an apple") + button("banana", "&#127820; It's a banana") + button("forget", "Forget all")
    text += "<div id='out'></div>"
    text += more("What if the labels are wrong?", "Try it: label some long yellow fruit as apples. The model copies your mistakes. AI learns whatever is in its data, including errors and unfairness.")
    text += mission("fruit", "Give at least 3 examples of each fruit.")
    return text


def fruit_dot(x, y, color, size):
    px = 20 + x * 2.6
    py = 220 - y * 2
    return "<circle cx='" + str(px) + "' cy='" + str(py) + "' r='" + str(size) + "' fill='" + color + "'/>"


def update_fruit():
    x = read("length")
    y = read("yellow")
    apples = number_of("apple_count")
    bananas = number_of("banana_count")
    svg = "<svg viewBox='0 0 300 240'><text x='150' y='237'>longer &#8594;</text><text x='35' y='14'>yellower &#8593;</text>"
    svg += get("dots") + fruit_dot(x, y, "#ffffff", 9) + "</svg>"
    if apples == 0 or bananas == 0:
        guess = "I need at least one of each before I can guess."
    else:
        to_apple = (x - number_of("apple_long") / apples) ** 2 + (y - number_of("apple_yellow") / apples) ** 2
        to_banana = (x - number_of("banana_long") / bananas) ** 2 + (y - number_of("banana_yellow") / bananas) ** 2
        if to_apple < to_banana:
            guess = "The white dot looks like an <b>apple</b> &#127822;"
        else:
            guess = "The white dot looks like a <b>banana</b> &#127820;"
    text = svg + "<p class='big'>" + guess + "</p><p class='note'>Examples: " + str(apples) + " apples, " + str(bananas) + " bananas. It compares the white dot with the average of each group.</p>"
    show("out", text)
    if apples >= 3 and bananas >= 3:
        win("fruit")


def draw_fruit(event):
    update_fruit()


def add_fruit(kind_name, color):
    add(kind_name + "_count", 1)
    add(kind_name + "_long", read("length"))
    add(kind_name + "_yellow", read("yellow"))
    put("dots", get("dots") + fruit_dot(read("length"), read("yellow"), color, 6))
    update_fruit()


def add_apple(event):
    add_fruit("apple", "#ff6b6b")


def add_banana(event):
    add_fruit("banana", "#ffd84d")


def clear_fruit():
    for kind_name in range(1, 3):
        if kind_name == 1:
            start = "apple"
        else:
            start = "banana"
        put(start + "_count", 0)
        put(start + "_long", 0)
        put(start + "_yellow", 0)
    put("dots", "")


def forget(event):
    clear_fruit()
    update_fruit()


# ---------- 1: next word ----------
def guess_page():
    text = "<h2>The guessing game</h2><p>You know how your phone suggests the next word while you type? A chatbot is a far bigger version of that. Finish this sentence the way you think an AI would:</p>"
    text += "<p class='big'>The cat sat on the ___</p>"
    text += button("g_mat", "mat") + button("g_sofa", "sofa") + button("g_moon", "moon") + button("g_tax", "taxes")
    text += "<div id='out'></div>"
    text += mission("guess", "Guess a word, then let the model pick 100 times.")
    return text


def chances(message):
    text = "<p><b>" + message + "</b></p>"
    text += bar("mat", 60) + bar("sofa", 30) + bar("moon", 9) + bar("taxes", 1)
    text += "<p>A language model gives each possible next piece a chance, then picks one. It adds that pick to the sentence and guesses again. A whole essay is built this way.</p>"
    text += button("roll", "Let the model pick 100 times") + "<div id='tally'></div>"
    show("out", text)
    on("roll", "click", roll_words)


def pick_mat(event):
    chances("Good pick. That is the model's favorite too.")


def pick_sofa(event):
    chances("Reasonable. The model likes that one second best.")


def pick_moon(event):
    chances("Possible in a storybook, so it gets a small chance.")


def pick_tax(event):
    chances("Bold. The model almost never says that.")


def roll_words(event):
    mat = 0
    sofa = 0
    moon = 0
    tax = 0
    for i in range(100):
        number = random.randint(1, 100)
        if number <= 60:
            mat += 1
        elif number <= 90:
            sofa += 1
        elif number <= 99:
            moon += 1
        else:
            tax += 1
    text = "<p>mat " + str(mat) + " | sofa " + str(sofa) + " | moon " + str(moon) + " | taxes " + str(tax) + "</p>"
    text += "<p class='note'>Press it again. Same chances, different results. That is one reason a chatbot can answer the same question two ways.</p>"
    show("tally", text)
    win("guess")


# ---------- build a language model ----------
def lab_page():
    text = "<h2>Build a language model</h2>"
    text += "<p>Now make your own next-word guesser. It reads your text and notes which word follows which. Change the text to anything you like.</p>"
    text += "<textarea id='book' rows='5' maxlength='1500'>i like to run. i like to eat pizza. my dog likes to run in the park. my dog likes pizza. i run to the park with my dog.</textarea>"
    text += "<label>Start word</label><input type='text' id='first' value='i' maxlength='20'>"
    text += button("make", "Write with my model") + "<div id='out'></div>"
    text += more("How is a real chatbot different?", "Yours looks at one word of context. A chatbot can look at many thousands of tokens at once, and it uses a neural network instead of a simple count. The loop is the same: predict, pick, add, repeat.")
    text += mission("lab", "Add your own sentences, then generate a line at least 8 words long.")
    return text


def is_letter(letter):
    for good in "abcdefghijklmnopqrstuvwxyz0123456789'":
        if good == letter:
            return True
    return False


def clean(text):
    result = " "
    for letter in lowercase(text):
        if is_letter(letter):
            result += letter
        elif letter == "." or letter == "!" or letter == "?":
            result += " . "
        else:
            result += " "
    return result


def first_word(text):
    word = ""
    for letter in clean(text) + " ":
        if letter != " ":
            word += letter
        elif word != "":
            break
    return word


def has_word(book, wanted):
    word = ""
    for letter in book + " ":
        if letter != " ":
            word += letter
        else:
            if word == wanted and word != "":
                return True
            word = ""
    return False


def next_word(book, current):
    previous = ""
    word = ""
    found = 0
    chosen = ""
    for letter in book + " ":
        if letter != " ":
            word += letter
        elif word != "":
            if previous == current:
                found += 1
                if random.randint(1, found) == 1:
                    chosen = word
            previous = word
            word = ""
    return chosen


def generate(event):
    book = clean(document["book"].value)
    current = first_word(document["first"].value)
    if not has_word(book, current):
        show("out", "<p class='bad'>My model never saw that start word. It only knows your text.</p>")
        return
    line = current
    count = 1
    for i in range(20):
        current = next_word(book, current)
        if current == "" or current == ".":
            break
        line += " " + current
        count += 1
    text = "<p class='bubble'>" + safe(line) + "</p><p class='note'>" + str(count) + " words. Press again for another.</p>"
    show("out", text)
    if count >= 8 and document["book"].value != document["book"].defaultValue:
        win("lab")


# ---------- 2: tokens ----------
def token_page():
    text = "<h2>Text gets chopped up</h2>"
    text += "<p>Models read <b>tokens</b>: whole words or chunks of words. Type something and watch it get chopped.</p>"
    text += "<input type='text' id='words' value='Unbelievably, my skateboarding hamster!' maxlength='120'>"
    text += "<div id='chips'></div>"
    text += "<p>Each token is swapped for an ID number, so the model only ever sees numbers. This is one reason chatbots have stumbled on questions like counting the letters in a word: they see chunks, not single letters.</p>"
    text += "<p class='note'>This chopper is simplified (it cuts long words every 5 letters). Real ones learn which chunks are common.</p>"
    text += mission("token", "Make exactly 7 tokens.")
    return text


def chip(piece, count):
    return "<span class='chip c" + str(count % 4) + "'>" + piece + "</span>"


def is_break(letter):
    for mark in " .,!?;:'-<>&":
        if mark == letter:
            return True
    return letter == '"'


def update_tokens():
    piece = ""
    size = 0
    result = ""
    count = 0
    for letter in document["words"].value:
        if is_break(letter):
            if piece != "":
                result += chip(piece, count)
                count += 1
                piece = ""
                size = 0
            if letter != " ":
                result += chip(safe(letter), count)
                count += 1
        else:
            piece += letter
            size += 1
            if size == 5:
                result += chip(piece, count)
                count += 1
                piece = ""
                size = 0
    if piece != "":
        result += chip(piece, count)
        count += 1
    show("chips", result + "<p><b>" + str(count) + " tokens</b></p>")
    if count == 7:
        win("token")


def chop(event):
    update_tokens()


# ---------- 3: meaning map ----------
def map_page():
    text = "<h2>Numbers that hold meaning</h2>"
    text += "<p>Each token becomes a long list of numbers. Words used in similar ways end up with similar numbers, like neighbors on a map. Here the map has only 2 numbers. Move your mystery dot.</p>"
    text += slider("alive", "How animal-like", 0, 100, 70)
    text += slider("size", "How big", 0, 100, 30)
    text += "<div id='map'></div><p id='near' class='big'></p>"
    text += "<p class='note'>Real models use hundreds or thousands of numbers per token, and nobody labels them. Training finds them.</p>"
    text += mission("map", "Move YOU until the closest meaning is elephant.")
    return text


def dot(x, y, label, color):
    px = 20 + x * 2.6
    py = 220 - y * 2
    text = "<circle cx='" + str(px) + "' cy='" + str(py) + "' r='7' fill='" + color + "'/>"
    above = py - 11
    if label == "YOU":
        above = py + 19
    text += "<text x='" + str(px) + "' y='" + str(above) + "'>" + label + "</text>"
    return text


def distance(x, y, my_x, my_y):
    return ((x - my_x) ** 2 + (y - my_y) ** 2) ** 0.5


def update_map():
    x = read("alive")
    y = read("size")
    best_word = "kitten"
    best = distance(90, 12, x, y)
    if distance(92, 90, x, y) < best:
        best_word = "elephant"
        best = distance(92, 90, x, y)
    if distance(8, 82, x, y) < best:
        best_word = "bus"
        best = distance(8, 82, x, y)
    if distance(5, 8, x, y) < best:
        best_word = "pebble"
        best = distance(5, 8, x, y)
    if distance(55, 28, x, y) < best:
        best_word = "robot dog"
    svg = "<svg viewBox='0 0 300 240'>"
    svg += "<text x='150' y='237'>animal-like &#8594;</text><text x='22' y='14'>big &#8593;</text>"
    svg += dot(90, 12, "kitten", "#f7b955") + dot(92, 90, "elephant", "#f7b955")
    svg += dot(8, 82, "bus", "#6cc4ff") + dot(5, 8, "pebble", "#6cc4ff")
    svg += dot(55, 28, "robot dog", "#c59bff") + dot(x, y, "YOU", "#ff6b8a")
    show("map", svg + "</svg>")
    show("near", "Closest meaning: <b>" + best_word + "</b>")
    if best_word == "elephant":
        win("map")


def draw_map(event):
    update_map()


# ---------- 4: neuron ----------
def neuron_page():
    text = "<h2>One artificial neuron</h2>"
    text += "<p>A neural network is made of tiny calculators. Each one multiplies its inputs by <b>weights</b> (how much each input matters), adds them up and passes on the result. This one decides: go for a run?</p>"
    text += slider("sun", "Nice weather (input)", 0, 10, 7)
    text += slider("tired", "Tired legs (input)", 0, 10, 4)
    text += slider("w_sun", "Weight for weather", -5, 5, 3)
    text += slider("w_tired", "Weight for tired legs", -5, 5, -2)
    text += "<div id='out'></div>"
    text += "<p>Try making the weight for tired legs positive. Now you have built a runner with questionable judgment. Changing weights changes behavior.</p>"
    text += mission("neuron", "Keep nice weather at 2 or less and still make it fire.")
    return text


def update_neuron():
    sun = read("sun")
    tired = read("tired")
    w_sun = read("w_sun")
    w_tired = read("w_tired")
    total = sun * w_sun + tired * w_tired
    text = "<p class='math'>" + str(sun) + " x " + str(w_sun) + " + " + str(tired) + " x " + str(w_tired) + " = <b>" + str(total) + "</b></p>"
    if total > 10:
        text += "<div class='lamp lit'>FIRES: go run!</div>"
    else:
        text += "<div class='lamp'>quiet: stay in (needs more than 10)</div>"
    show("out", text)
    if sun <= 2 and total > 10:
        win("neuron")


def fire(event):
    update_neuron()


# ---------- a tiny network ----------
def network_page():
    text = "<h2>A tiny network</h2>"
    text += "<p>One neuron can't do much. Connect several in layers and they can. Here two middle neurons each look for something, and the last one combines them. Brighter means more active.</p>"
    text += slider("ears", "Pointy ears", 0, 10, 8) + slider("bark", "Barking", 0, 10, 2)
    text += "<div id='out'></div>"
    text += "<p>Real models have billions of weights. No single neuron has to mean \"cat\". Meaning is spread across many of them.</p>"
    text += mission("net", "Make the network say DOG.")
    return text


def node(x, y, level, label):
    text = "<circle cx='" + str(x) + "' cy='" + str(y) + "' r='22' fill='#ff6b8a' opacity='" + str(0.15 + level * 0.085) + "'/>"
    text += "<text x='" + str(x) + "' y='" + str(y + 37) + "'>" + label + "</text>"
    return text


def wire(x1, y1, x2, y2, strength):
    return "<line x1='" + str(x1) + "' y1='" + str(y1) + "' x2='" + str(x2) + "' y2='" + str(y2) + "' stroke='#6cc4ff' stroke-width='" + str(1 + strength / 2) + "'/>"


def update_network():
    ears = read("ears")
    bark = read("bark")
    cat = ears - bark
    if cat < 0:
        cat = 0
    dog = bark - 2
    if dog < 0:
        dog = 0
    svg = "<svg viewBox='0 0 300 210'>"
    svg += wire(45, 50, 150, 50, ears) + wire(45, 140, 150, 50, bark) + wire(45, 140, 150, 140, bark)
    svg += wire(150, 50, 255, 95, cat) + wire(150, 140, 255, 95, dog)
    svg += node(45, 50, ears, "ears") + node(45, 140, bark, "bark")
    svg += node(150, 50, cat, "cat clue") + node(150, 140, dog, "dog clue")
    svg += node(255, 95, cat + dog, "answer") + "</svg>"
    if cat > dog:
        answer_word = "CAT &#128049;"
    elif dog > cat:
        answer_word = "DOG &#128054;"
        win("net")
    else:
        answer_word = "not sure &#129300;"
    show("out", svg + "<p class='big'>The network says: <b>" + answer_word + "</b></p>")


def think(event):
    update_network()


# ---------- 5: training ----------
def train_page():
    text = "<h2>Training: learning from mistakes</h2>"
    text += "<p>Nobody types the weights in. They start out wrong and get nudged. This tiny AI must learn that <b>2 should become 6</b>. It guesses 2 x weight.</p>"
    text += slider("rate", "Nudge size (learning rate)", 1, 30, 4)
    text += button("one", "Train 1 step") + button("ten", "Train 10 steps") + button("reset", "Reset")
    text += "<div id='out'></div>"
    text += "<p>The curve shows how wrong each weight is. Training walks downhill. Now reset, set the nudge size to 30 and watch it overshoot.</p>"
    text += "<p class='note'>A chatbot first trains by guessing the next token across enormous amounts of text. Then more training, with human feedback among other things, teaches it to be a helpful assistant.</p>"
    text += mission("train", "Get the error to almost zero in 3 steps or fewer. Find the right nudge size.")
    return text


def draw_training():
    weight = float(get("weight"))
    steps = number_of("steps")
    guess = 2 * weight
    wrong = (guess - 6) ** 2
    svg = "<svg viewBox='0 0 300 170'><polyline fill='none' stroke='#6cc4ff' stroke-width='3' points='"
    for i in range(61):
        w = i / 10
        svg += str(i * 5) + "," + str(150 - (w - 3) ** 2 * 15) + " "
    shown = weight
    if shown < 0:
        shown = 0
    if shown > 6:
        shown = 6
    svg += "'/><circle cx='" + str(shown * 50) + "' cy='" + str(150 - (shown - 3) ** 2 * 15) + "' r='8' fill='#ff6b8a'/>"
    svg += "<text x='150' y='167'>best weight is at the bottom</text></svg>"
    text = svg + "<p class='math'>step " + str(steps) + " | weight " + str(round(weight, 2))
    text += " | guess " + str(round(guess, 2)) + " | error " + str(round(wrong, 2)) + "</p>"
    if wrong < 0.01:
        text += "<p class='good'>Learned it!</p>"
    elif wrong > 40 and steps > 0:
        text += "<p class='bad'>The nudges are too big. It is flying off the chart.</p>"
    show("out", text)
    if wrong < 0.05 and steps <= 3:
        win("train")


def train(times):
    weight = float(get("weight"))
    steps = number_of("steps")
    rate = read("rate") / 100
    for i in range(times):
        if weight < 1000 and weight > -1000:
            slope = 8 * (weight - 3)
            weight = weight - rate * slope
            steps += 1
    put("weight", weight)
    put("steps", steps)
    draw_training()


def train_one(event):
    train(1)


def train_ten(event):
    train(10)


def restart_training():
    put("weight", 0.0)
    put("steps", 0)
    draw_training()


def reset_training(event):
    restart_training()


def rate_moved(event):
    read("rate")


# ---------- attention ----------
def attention_page():
    text = "<h2>Attention: what does \"it\" mean?</h2>"
    text += "<p>A <b>transformer</b>, the design behind most chatbots, lets each token look back at other tokens and decide which ones matter. Flip the last word and watch where \"it\" looks.</p>"
    text += button("big", "...too BIG") + button("small", "...too SMALL")
    text += "<div id='out'></div>"
    text += "<p>A network stacks many layers of attention and neurons. Each layer refines the numbers, so \"it\" picks up the meaning of the thing it points to.</p>"
    text += "<p class='note'>These percentages are made up to show the idea.</p>"
    text += mission("attend", "Make \"it\" point at the suitcase.")
    return text


def attend(word, trophy, suitcase):
    text = "<p class='big'>The trophy did not fit in the suitcase because <mark>it</mark> was too " + word + ".</p>"
    text += bar("trophy", trophy) + bar("suitcase", suitcase) + bar("other", 100 - trophy - suitcase)
    show("out", text)


def too_big(event):
    attend("big", 82, 10)


def too_small(event):
    attend("small", 12, 80)
    win("attend")


# ---------- you are the trainer ----------


def coach_page():
    put("kind", 50)
    put("votes", 0)
    text = "<h2>You are the trainer</h2>"
    text += "<p>A model fresh from next-token training continues text. It isn't yet a good helper. So people compare answers, and the model is nudged toward the ones they prefer.</p>"
    text += "<p class='big'>User: \"How do I boil an egg?\"</p>"
    text += "<p>Tap the better answer, a few times.</p>"
    text += "<button class='item' id='useful'>A: Cover eggs with water, boil, then time about 10 minutes and cool them.</button>"
    text += "<button class='item' id='useless'>B: How do I boil an egg? How do I fry an egg? How do I...</button>"
    text += "<div id='out'></div>"
    text += more("Is there a catch?", "A model can learn to please its raters. If people reward flattery, it may flatter. Who gives the feedback, and what they reward, matters.")
    text += mission("coach", "Train it until one style is at least 90% likely.")
    return text


def show_coach():
    kind = number_of("kind")
    text = "<p>After " + get("votes") + " votes, the model answers like:</p>" + bar("A", kind) + bar("B", 100 - kind)
    show("out", text)
    if kind >= 90 or kind <= 10:
        win("coach")


def vote_a(event):
    add("kind", round((100 - number_of("kind")) * 0.35))
    add("votes", 1)
    show_coach()


def vote_b(event):
    add("kind", -round(number_of("kind") * 0.35))
    add("votes", 1)
    show_coach()


# ---------- 7: temperature ----------
def heat_page():
    text = "<h2>The creativity dial</h2>"
    text += "<p>\"My favorite food is ___\". A setting called <b>temperature</b> reshapes the chances before the model picks. Low plays it safe. High takes risks.</p>"
    text += slider("temp", "Temperature (x10)", 2, 30, 10)
    text += "<div id='out'></div>" + button("write", "Generate 12 answers") + "<p id='answers'></p>"
    text += mission("heat", "Get gravel to show up in an answer.")
    return text


def adjusted(chance):
    temperature = int(document["temp"].value) / 10
    return chance ** (1 / temperature)


def update_heat():
    read("temp")
    pizza = adjusted(0.5)
    tacos = adjusted(0.25)
    sushi = adjusted(0.15)
    soup = adjusted(0.08)
    gravel = adjusted(0.02)
    total = pizza + tacos + sushi + soup + gravel
    text = bar("pizza", pizza / total * 100) + bar("tacos", tacos / total * 100)
    text += bar("sushi", sushi / total * 100) + bar("soup", soup / total * 100)
    text += bar("gravel", gravel / total * 100)
    show("out", text)


def heat(event):
    update_heat()


def one_answer():
    pizza = adjusted(0.5)
    tacos = adjusted(0.25)
    sushi = adjusted(0.15)
    soup = adjusted(0.08)
    gravel = adjusted(0.02)
    spot = random.random() * (pizza + tacos + sushi + soup + gravel)
    if spot < pizza:
        return "pizza"
    elif spot < pizza + tacos:
        return "tacos"
    elif spot < pizza + tacos + sushi:
        return "sushi"
    elif spot < pizza + tacos + sushi + soup:
        return "soup"
    return "gravel"


def write_answers(event):
    result = ""
    gravel_seen = False
    for i in range(12):
        word = one_answer()
        if word == "gravel":
            gravel_seen = True
        result += "<span class='chip c" + str(i % 4) + "'>" + word + "</span>"
    show("answers", result)
    if gravel_seen:
        win("heat")


# ---------- 8: making things up ----------
def fib_page():
    text = "<h2>Confident and wrong</h2>"
    text += "<p>Ask a toy model: <b>\"Who invented the Zorvex spoon?\"</b> There is no such thing. I made it up.</p>"
    text += button("ask", "Ask the toy model") + button("check", "Ask a more careful one")
    text += "<div id='out'></div>"
    text += "<p>The goal of next-token guessing is text that <i>fits</i>. Fitting and true often match, but not always. A made-up answer is called a <b>hallucination</b>.</p>"
    text += "<p>Better training and letting a model search real sources help. You should still check facts that matter.</p>"
    return text


def pick_name():
    number = random.randint(1, 4)
    if number == 1:
        return "Dr. Elena Marsh"
    elif number == 2:
        return "Professor Otto Blunt"
    elif number == 3:
        return "Harriet Quill"
    return "Sir Milo Fenwick"


def make_up(event):
    year = random.randint(1840, 1960)
    text = "<p class='bubble'>The Zorvex spoon was invented by " + pick_name() + " in " + str(year) + ".</p>"
    text += "<p class='bad'>Sounds real. Press again and the \"facts\" change.</p>"
    show("out", text)


def careful(event):
    show("out", "<p class='bubble'>I can't find anything about a Zorvex spoon, so I don't know who invented it.</p><p class='good'>Less exciting, far more useful.</p>")


# ---------- myth or fact, final quiz ----------


def myth_page():
    put("question", 1)
    put("score", 0)
    put("final", 0)
    return "<h2>Myth or fact</h2><div id='quiz'></div>" + mission("myth", "Get all 5.")


def quiz_page():
    put("question", 1)
    put("score", 0)
    put("final", 1)
    return "<h2>Final quiz</h2><div id='quiz'></div>" + mission("quiz", "Score 7 or more out of 8.")


def total_questions():
    if get("final") == "1":
        return 8
    return 5


def ask(prompt, first, second, third):
    put("answered", 0)
    text = "<p class='note'>Question " + get("question") + " of " + str(total_questions()) + "</p><p class='big'>" + prompt + "</p>"
    text += "<button class='item' id='a1' value='1'>" + first + "</button>"
    text += "<button class='item' id='a2' value='2'>" + second + "</button>"
    if third != "":
        text += "<button class='item' id='a3' value='3'>" + third + "</button>"
    show("quiz", text + "<div id='result'></div>")
    on("a1", "click", choose)
    on("a2", "click", choose)
    if third != "":
        on("a3", "click", choose)


def set_answer(number, why):
    put("right", number)
    put("reason", why)


def myth_question():
    question = number_of("question")
    if question == 1:
        ask("A chatbot looks up every answer in a giant list of saved replies.", "Myth", "Fact", "")
        set_answer(1, "It builds each reply token by token.")
    elif question == 2:
        ask("AI can pick up unfair patterns from its training data.", "Myth", "Fact", "")
        set_answer(2, "It learns what it is shown, good and bad.")
    elif question == 3:
        ask("If an answer sounds confident, it has been checked.", "Myth", "Fact", "")
        set_answer(1, "Tone and truth are separate things.")
    elif question == 4:
        ask("Some chatbots can use tools, such as web search.", "Myth", "Fact", "")
        set_answer(2, "The app runs the tool and hands the results back as more text to read.")
    else:
        ask("A chatbot learns for good from every message the moment you send it.", "Myth", "Fact", "")
        set_answer(1, "The weights normally stay fixed while you chat. Apps may save notes, and some chats may be used in later training, depending on settings.")


def quiz_question():
    question = number_of("question")
    if question == 1:
        ask("What does a language model do over and over?", "Looks up saved answers", "Predicts the next token", "Asks a human")
        set_answer(2, "Predict, pick, add, repeat.")
    elif question == 2:
        ask("What changes during training?", "The weights", "The alphabet", "The screen")
        set_answer(1, "Training nudges the weights.")
    elif question == 3:
        ask("What is a token?", "A password", "A robot coin", "A word or chunk of a word")
        set_answer(3, "Models read text in chunks.")
    elif question == 4:
        ask("To a computer, a picture is...", "A grid of numbers", "A tiny painting", "A sentence")
        set_answer(1, "Every pixel is stored as numbers.")
    elif question == 5:
        ask("Attention helps a model...", "Stay awake", "Decide which other tokens matter", "Type faster")
        set_answer(2, "That is how \"it\" finds the trophy.")
    elif question == 6:
        ask("Turning temperature up makes answers...", "Always correct", "Shorter", "More varied")
        set_answer(3, "Unlikely picks get a better chance.")
    elif question == 7:
        ask("Labeled examples used for learning are called...", "Training data", "Homework", "Hardware")
        set_answer(1, "Like your apples and bananas.")
    else:
        ask("A confident answer is...", "Always true", "Worth checking if it matters", "Always false")
        set_answer(2, "Check facts that matter.")


def next_question():
    final = get("final") == "1"
    score = number_of("score")
    if number_of("question") > total_questions():
        text = "<p class='big'>You scored " + str(score) + " out of " + str(total_questions()) + ".</p>" + button("again", "Try again")
        show("quiz", text)
        on("again", "click", retry)
        if final and score >= 7:
            win("quiz")
        if not final and score == 5:
            win("myth")
    elif final:
        quiz_question()
    else:
        myth_question()


def retry(event):
    put("question", 1)
    put("score", 0)
    next_question()


def choose(event):
    if get("answered") == "1":
        return
    put("answered", 1)
    choice = int(event.currentTarget.value)
    right = number_of("right")
    if choice == right:
        add("score", 1)
        event.currentTarget.class_name = "item yes"
        text = "<p class='good'>Correct! " + get("reason") + "</p>"
    else:
        event.currentTarget.class_name = "item no"
        document["a" + str(right)].class_name = "item yes"
        text = "<p class='bad'>Not quite. " + get("reason") + "</p>"
    show("result", text + button("onward", "Continue"))
    on("onward", "click", go_on)


def go_on(event):
    add("question", 1)
    next_question()


# ---------- the big picture ----------
def step_text(number):
    if number == 1:
        return "Your message is chopped into <b>tokens</b>."
    elif number == 2:
        return "Each token becomes a list of <b>numbers</b> that carry meaning."
    elif number == 3:
        return "<b>Attention</b> and <b>neurons</b> mix those numbers, layer after layer, using trained <b>weights</b>."
    elif number == 4:
        return "Out comes a <b>chance</b> for every possible next token."
    elif number == 5:
        return "One token is <b>picked</b>. Temperature affects how daring the pick is."
    return "That token is added on, and the whole thing <b>repeats</b> until the reply is done."


def end_page():
    put("step", 1)
    text = "<h2>The big picture</h2><p>Follow your message through a chatbot.</p><div id='out'></div>" + button("walk", "Next step")
    text += "<p class='big'>Stars: " + get("stars") + " of 16</p>"
    if number_of("stars") == 16:
        text += "<div class='lamp lit'>&#127942; Every challenge complete!</div>"
    else:
        text += "<p class='note'>Open the menu to hunt for the ones you missed.</p>"
    return text


def draw_steps():
    step = number_of("step")
    text = ""
    for number in range(1, step + 1):
        text += "<div class='step'><b>" + str(number) + "</b><span>" + step_text(number) + "</span></div>"
    show("out", text)
    document["walk"].disabled = step == 6


def walk(event):
    if number_of("step") < 6:
        add("step", 1)
        draw_steps()


# ---------- page switching ----------
def draw():
    page = number_of("page")
    if page == 0:
        show("app", start_page())
        on("menu2", "click", menu_page)
    elif page == 1:
        sort_right = 0
        show("app", isai_page())
        show_thing()
    elif page == 2:
        show("app", rules_page())
        on("rule", "input", check_rule)
        update_rules()
    elif page == 3:
        show("app", pixel_page())
        for i in range(25):
            on("p" + str(i), "click", paint)
        on("clear", "click", clear_grid)
        look()
    elif page == 4:
        clear_fruit()
        show("app", fruit_page())
        on("length", "input", draw_fruit)
        on("yellow", "input", draw_fruit)
        on("apple", "click", add_apple)
        on("banana", "click", add_banana)
        on("forget", "click", forget)
        update_fruit()
    elif page == 5:
        show("app", guess_page())
        on("g_mat", "click", pick_mat)
        on("g_sofa", "click", pick_sofa)
        on("g_moon", "click", pick_moon)
        on("g_tax", "click", pick_tax)
    elif page == 6:
        show("app", lab_page())
        on("make", "click", generate)
    elif page == 7:
        show("app", token_page())
        on("words", "input", chop)
        update_tokens()
    elif page == 8:
        show("app", map_page())
        on("alive", "input", draw_map)
        on("size", "input", draw_map)
        update_map()
    elif page == 9:
        show("app", neuron_page())
        on("sun", "input", fire)
        on("tired", "input", fire)
        on("w_sun", "input", fire)
        on("w_tired", "input", fire)
        update_neuron()
    elif page == 10:
        show("app", network_page())
        on("ears", "input", think)
        on("bark", "input", think)
        update_network()
    elif page == 11:
        show("app", train_page())
        on("one", "click", train_one)
        on("ten", "click", train_ten)
        on("reset", "click", reset_training)
        on("rate", "input", rate_moved)
        restart_training()
    elif page == 12:
        show("app", attention_page())
        on("big", "click", too_big)
        on("small", "click", too_small)
        attend("big", 82, 10)
    elif page == 13:
        show("app", coach_page())
        on("useful", "click", vote_a)
        on("useless", "click", vote_b)
        show_coach()
    elif page == 14:
        show("app", heat_page())
        on("temp", "input", heat)
        on("write", "click", write_answers)
        update_heat()
    elif page == 15:
        show("app", fib_page())
        on("ask", "click", make_up)
        on("check", "click", careful)
    elif page == 16:
        show("app", myth_page())
        next_question()
    elif page == 17:
        show("app", quiz_page())
        next_question()
    else:
        show("app", end_page())
        on("walk", "click", walk)
        draw_steps()

    save("page", page)
    document["progress"].style.width = str(page / (LAST - 1) * 100) + "%"
    document["where"].text = chapter_name(page)
    document["back"].disabled = page == 0
    label = "Next"
    if page == 0:
        label = "Begin the tour"
    if page == LAST - 1:
        label = "Start over"
    document["next"].text = label
    show("fx", "")
    banner(page)
    document["scroll"].scrollTop = 0


def go_next(event):
    put("page", (number_of("page") + 1) % LAST)
    draw()


def go_back(event):
    if number_of("page") > 0:
        add("page", -1)
        draw()


load_stars()
count_stars()
put("page", int(load("page", "0")) % LAST)
on("next", "click", go_next)
on("back", "click", go_back)
on("menu", "click", menu_page)
draw()
