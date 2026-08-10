import os
phases = {"pc": "Pre-Classic", "c": "Classic", "4k": "4k", "in": "Indev", "inf": "Infdev", "a": "Alpha", "b": "Beta", "ct": "Experiment Combat Test", "combat": "Experiment Combat Test", "af": "April Fools", "rd": "Rubydung", "mc": "Minecraft"}
months = ["", "January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
trivial_tags = {"launcher": "(launcher version)", "renew": "(renewed signature)", "pcgamer": "PC Gamer demo", "c": "(creative)", "s": "(survival)"}
trivial_snapshot_tags = {"preview": "Preview", "trailer": "(trailer showcase)", "tominecon": "(Minecon showcase)", "wip": "Work in Progress",}
trivial_experiment_tags = {"unobf": "Unobfuscated"}

def generate_full_name(name):
    short_name = name.replace("∞", "infinite")
    if short_name[-1] == "*" or short_name[-1] == "#":
        short_name = short_name[:-1]
    phase = "Release"
    base_number = ""
    full_name = ""
    phase_short_length = 0
    date = ""
    year = ""
    month = ""
    day = ""
    time = ""
    hour = ""
    minute = ""
    for checking_phase in phases:
        if short_name.startswith(checking_phase):
            phase = phases[checking_phase]
            phase_short_length = len(checking_phase)
    if phase == "Release" and short_name.__contains__("w"): phase = "Snapshot"

    string_parts = short_name[phase_short_length:].split("-")
    base_number = string_parts[0]
    if phase == "Alpha":
        base_number = "v" + base_number
    elif phase == "Classic" and base_number.__contains__("st"):
        survival_test_index = base_number.find("st")
        base_number = base_number[:survival_test_index - 1] + " Survival Test " + base_number[survival_test_index + 3:]
        if base_number[-1] == " ": base_number = base_number[:-1]
    elif phase == "April Fools" and base_number.__contains__("shareware"):
        shareware_index = base_number.find("shareware")
        base_number = base_number[:shareware_index] + " Shareware v" + base_number[shareware_index + 9:]
        if base_number[-1] == " ": base_number = base_number[:-1]
    if base_number == "":
        full_name = full_name + base_number
    else:
        full_name = full_name + " " + base_number

    for string_part in string_parts[1:]:
        if string_part.isdigit():
            if len(string_part) == 8:  # date
                year = string_part[:4]
                month = string_part[4:6]
                day = string_part[6:8]
                prefix = "th"
                if str(day)[-2] != "1":
                    if int(day) % 10 == 1:
                        prefix = "st"
                    elif int(day) % 10 == 2:
                        prefix = "nd"
                    elif int(day) % 10 == 3:
                        prefix = "rd"
                if 1 <= int(month) <= 12:
                    month = months[int(month)]
                    date = "(from " + month + " " + str(int(day)) + prefix + ", " + year + ")"
                    full_name = full_name + " " + date
            elif len(string_part) == 6:
                day = string_part[:2]
                hour = str(int(string_part[2:4]))
                minute = string_part[4:6]
                prefix = "th"
                if str(day)[-2] != "1":
                    if int(day) % 10 == 1:
                        prefix = "st"
                    elif int(day) % 10 == 2:
                        prefix = "nd"
                    elif int(day) % 10 == 3:
                        prefix = "rd"
                full_name = full_name + " (from the " + str(int(day)) + prefix + " at " + hour + ":" + minute + ")"
            elif len(string_part) == 4:  # time
                hour = str(int(string_part[:2]))
                minute = string_part[2:4]
                time = "(at " + hour + ":" + minute + ")"
                full_name = full_name + " " + time
            elif len(string_part) == 1:  # revision
                revision = "(revision " + string_part + ")"
                full_name = full_name + " " + revision
        else:
            if string_part.startswith("dev") and string_part[3:].isdigit():
                developer_build = string_part[3:]
                full_name = full_name + " Developer Build " + developer_build
                if phase == "Release": phase = "Snapshot"
            elif string_part.startswith("snap") and string_part[4:].isdigit():
                snapshot = string_part[4:]
                full_name = full_name + " Snapshot " + snapshot
                if phase == "Release": phase = "Snapshot"
            elif string_part.startswith("rc") and string_part[2:].isdigit():
                release_candidate = string_part[2:]
                full_name = full_name + " Release Candidate " + release_candidate
                if phase == "Release": phase = "Snapshot"
            elif string_part.startswith("tb") and string_part[2:].isdigit():
                test_build = string_part[2:]
                full_name = full_name + " Test Build " + test_build
                if phase == "Release": phase = "Snapshot"
            elif string_part.startswith("exp") and string_part[3:].isdigit():
                experimental_snapshot = string_part[3:]
                full_name = full_name + " Experimental Snapshot " + experimental_snapshot
                if phase == "Release": phase = "Experiment"
            elif string_part.startswith("es") and string_part[2:].isdigit():
                experimental_snapshot = string_part[2:]
                full_name = full_name + " Experimental Snapshot " + experimental_snapshot
                if phase == "Release": phase = "Experiment"
            elif string_part.startswith("b") and string_part[1:].isdigit():
                experimental_snapshot = string_part[1:]
                full_name = full_name + " Beta " + experimental_snapshot
                if phase == "Release": phase = "Snapshot"
            elif (string_part.startswith("pre") and string_part[3:].isdigit()) or string_part == "pre":
                if phase == "Release": phase = "Snapshot"
                if string_part[3:].isdigit():
                    pre_release = string_part[3:]
                    full_name = full_name + " Pre-Release " + pre_release
            else:
                tag_found = False
                for trivial_tag in trivial_tags:
                    if string_part == trivial_tag:
                        full_name = full_name + " " + trivial_tags[trivial_tag]
                        tag_found = True
                        break
                if not tag_found:
                    for trivial_snapshot_tag in trivial_snapshot_tags:
                        if string_part == trivial_snapshot_tag:
                            full_name = full_name + " " + trivial_snapshot_tags[trivial_snapshot_tag]
                            if phase == "Release": phase = "Snapshot"
                            tag_found = True
                            break
                if not tag_found:
                    for trivial_experiment_tag in trivial_experiment_tags:
                        if string_part == trivial_experiment_tag:
                            full_name = full_name + " " + trivial_experiment_tags[trivial_experiment_tag]
                            if phase == "Release" or phase == "Snapshot": phase = "Experiment"
                            tag_found = True
                            break
                if not tag_found:
                    full_name = full_name + " (\"" + string_part + "\" version)"

    full_name = phase + full_name
    return full_name

def choose_mode_menu():
    print("\nDo you want to generate names one at a time or multiple from a file?")
    option = ""
    while option != "1" and option != "2" and option != "0":
        option = input("[1] One at a time | [2] Use file | [0] Terminate program | ")
    if option == "1":
        one_at_a_time()
    elif option == "2":
        use_file()

def one_at_a_time():
    name = ""
    print("\nYou chose to generate names one at a time. To go back, type \'0\'")
    while name != "0":
        name = input("Enter a short name to generate a full version name: ")
        if name != "0" and name != "": print(generate_full_name(name))
    choose_mode_menu()

def use_file():
    input_provided = False
    while not input_provided:
        if not os.path.isfile("input.txt"):
            with open("input.txt", "w+", encoding='utf-8') as input_file:
               input_file.write("")
        input("\nPaste your desired input versions in the \'input.txt\' file, each on a different line. Type anything to proceed. ")
        if os.path.isfile("input.txt"):
            input_provided = True
    inputs = []
    result_string = ""
    with open("input.txt", "r", encoding='utf-8') as file:
        inputs = file.read().splitlines()
    for name in inputs:
        if len(name) == 0: continue
        result_string = result_string + generate_full_name(name) + "\n"
    result_string = result_string[:-1]
    with open("output.txt", "w+", encoding='utf-8') as output_file:
        output_file.write(result_string)
    input("\nDone! All full names have been saved in the \'output.txt\' file. Type anything to go back. ")
    choose_mode_menu()

print("Hi, this is a silly little program made by Knopsan which generates a full Minecraft version name based on a shortened one.")
print("Short version names exist to make them more compact and also to disambiguate them if multiple ones were released with the same label.")
print("There is one problem with them, however, and that is there is no agreed way to decrypt most of them, which might make them confusing for some readers, or just ugly, like \"Beta 1.9 Pre-Release 3-1\".")
print("It's also just fun to think about how these compact strings of characters may be interpreted as something meaningful.")
print("This program supports Pre-Classic versions, Classic, Infdev, Alpha, Beta, Releases, Snapshots, Pre-Releases, Release Candidates and more.")
print("\n--- Examples ---")
print("26.2 |", generate_full_name("26.2"))
print("c0.0.12a_03-20090520 |", generate_full_name("c0.0.12a_03-20090520"))
print("13w41b-1507 |", generate_full_name("13w41b-1507"))
print("b1.9-pre4-dev11 |", generate_full_name("b1.9-pre4-dev11"))

choose_mode_menu()




